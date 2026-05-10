# done 1 2 3
#1
""" 1.Digit Product Analyzer System

A data analytics company studies patterns in numeric transaction IDs to detect hidden behaviors.

For every entered number, the system analyzes relationships between its digits.

Write a program to:

Find the product of every pair of adjacent digits
Display all the products
Find the sum of all these products
Find the smallest product value
If the sum of products is divisible by the total number of digits, print Stable Number
Otherwise print Unstable Number

Use loops wherever required.

Input:
57294

Output:
Products: 35 14 18 36
Sum = 103
Smallest = 14
Unstable Number """
#solution 1
num=int(input("Enter the Number::"))
n=str(num)
l=len(n)
rev=0
for i in range(l):
    rem=num%10
    rev=rev*10+rem
    num//=10
temp=rev
strev=str(rev)
l2=len(strev)
mul=1
sum=0
i=1
s=81
while l2>i:
    rem1=rev%10
    rev//=10
    rem2=rev%10
    mul=rem1*rem2
    if s>mul:
        s=mul
    sum+=mul
    i+=1
    print(mul,end=" ")
print()
print("Sum = ",sum)
print("Smallest mo =",s)
if sum%l==0:
    print("Stable number")
else:
    print("Unstable Number") 

#2
""" 2.
Digit Order Break Analyzer

A number validation system checks whether digits of an ID follow a strict increasing pattern. The moment the pattern breaks, the system stops further checking.

Write a program to:

Traverse the digits from left to right
Check whether each digit is greater than the previous digit
If the pattern breaks at any point, stop checking further using break
Display the position where the order breaks (1-based index)
If no break occurs, print Strictly Increasing Number

Use loops and break wherever required.

Input:
12357

Output:
Strictly Increasing Number

Input:
12342

Output:
Break at position = 4
Not Increasing Number """
#solution2
""" num=int(input("Enter the Number::"))
n=str(num)
l=len(n)
flag=True
i=l
for i in range(l):
    digit=num%10
    num=num//10
    digit2=num%10
    #i+=1
    if digit2<digit:
        flag=True
    else:
        flag=False
        break
if flag:
    print("Increasing Number ")
else:
    print("Not Increasing Number")
    print("Break at position",l-i) """
    
#3
""" 3.
Zero Detection & Early Termination System

A financial system scans transaction IDs digit by digit. If a digit '0' is found, the system immediately stops processing further digits for security reasons.

Write a program to:

Traverse each digit of the number from right to left
Display each digit processed before encountering 0
Stop the loop immediately when 0 is found using break
Count how many digits were processed before termination
If no zero is found, print No Zero Found

Use loops and break wherever required.

Input:
572049

Output:
Digits Processed: 9 4
Count = 2
Zero Found - Process Stopped

Input:
56789

Output:
Digits Processed: 9 8 7 6 5
Count = 5
No Zero Found """
#solutionn3
""" n=int(input("Enter the n ="))
l=len(str(n))
count=0
i=0
while l>i:
    digit=n%10
    print("Digits Processed:",digit)
    count+=1
  #  print(count)
    n//=10
    i+=1
    
    if digit<1:
        print("Zero Found - Process Stopped")
        break
else:
    print("No Zero Found")
print("Count = ",count) """


#4
""" 4.
1. Digit Gap Consistency Checker

A number analysis system checks whether the gap between digits follows a consistent pattern.

Write a program to:

Find the absolute difference between first two digits
Compare this difference with all next adjacent digit differences
If any difference is not equal to the first difference, stop using break
Display:
- Initial gap
- Whether all gaps are same or not

Input:
8642

Output:
Initial Gap = 2
Consistent Pattern

Input:
97531

Output:
Initial Gap = 2
Consistent Pattern

Input:
5321

Output:
Initial Gap = 2
Pattern Break Detected """
#solution
""" num=int(input("Enter the Number::"))
n=str(num)
l=len(n)
rev=0
initialgap=0
for i in range(l):
    rem=num%10
    rev=rev*10+rem
    num//=10
for x  in range(l-1):
    digit=rev%10
    rev//=10
    digit2=rev%10
    gap=digit2-digit
    if  initialgap is  None:
        initialgap=gap
        print("Initial gap =",initialgap)
    if  gap!=initialgap:
        print("Pattern Break Detected")
        break
else:
    print("Consistent Pattern") """


"""
digit=rev%10
rev//=10
digit2=rev%10
gap=abs(digit2-digit)
print(gap)
for x in range(l):
    rem1=num%10
    num//=10
    rem2=num%10
    dhruv=abs(rem1-rem2)
print(dhruv)
if gap==dhruv:
    print("Consistent Pattern")
else:
    print("Not Consistent Pattern") """ 

#5
""" 5. Digit Alternating Sum System

A coding system calculates alternating sum of digits (add, subtract, add...).

Write a program to:

Traverse digits from left to right
Add first digit, subtract second, add third, and so on
Display final alternating sum
If result is positive → print Positive Pattern
Else → print Negative Pattern

Input:
1234

Output:
Result = -2
Negative Pattern

Input:
8642

Output:
Result = 8
Positive Pattern """
#solution 5
""" num=int(input("Enter the Number::"))
n=str(num)
l=len(n)
rev=0
for i in range(l):
    rem=num%10
    rev=rev*10+rem
    num//=10
count=1
r1=0
r2=0
while rev>0:
    t=rev%10
    if count%2!=0:
        r1=r2+t
    else:
        r2=r2+t
    rev=rev//10
    count+=1
result=r1=r2
print("Result ",result)
if  result<0:
    print("Negative pattern")
else:
    print("Positive Pattern") """


""" num=int(input("Enter the n=="))
n=str(num)
l=len(n)
result=0
for i  in  range(l):
    digit=int(n[i])
    if i%2==0:
        result+=digit
    else:
        result-=digit
print("Result= ",result)
if result<0:
    print("Negative  Pattern")
else:
    print("POsitivee  Pattern") """
 
""" for i in range(l):
    rem=num%10
    rev=rev*10+rem
    num//=10
print(rev)
for i in range(l):
    digit1=rev%10
    rev//=10
    digit2=rev%10
    rev//=10
    digit3=rev%10
    intialsum=digit1+digit2
    intialsub=intialsum-digit3
print(intialsub)
 """
"""
sum=0
sub=0
for i in range(l):
    digit1=rev%10
    rev//=10
    digit2=rev%10
    sum=digit1+digit2
    sub=sum-digit1
print(sum)  
print(sub)  
l2=len(str(rev))
for i in range(l2)  """



