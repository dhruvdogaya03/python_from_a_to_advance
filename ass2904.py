#1
""" 1. Triple Operation Prime Verification System

A cybersecurity company generates a security score from entered access code.

Write a program to:

- Find sum of digits of the number
- Reverse the number
- Find absolute difference between original number and reverse
- Add digit sum and difference
- Check whether final result is Prime or Not Prime

Input:
4215

Output:
Sum of Digits = 12
Reverse = 5124
Difference = 909
Final Result = 921
Not Prime
 """
#solution
""" n=int(input("Enter the n :: "))
temp=n
rev=0
sum=0
while n>0:
    digit=n%10
    sum+=digit
    rev=(rev*10)+digit
    n=n//10

print("The sum = ",sum)
print("Reverse = ",rev)
diff=abs(temp-rev)
print("Difference = ",diff)
addition=sum+diff
print("Addition = ",addition)
flag=True
for i in range(1,(addition//2)+1):
    if addition%i==0:
        flag=False
        print("Not Prime")
        break
    else:
        flag=True
        print("Prime") """
        
#2
""" 2. Multi Stage Prime Lock System

A smart locker opens only if final derived number is prime.

Write a program to:

- Find sum of digits
- Find product of digits
- Find difference between product and sum
- Count digits in difference
- Add digit count to difference
- Check whether final result is Prime or Not

Input:
234

Output:
Sum = 9
Product = 24
Difference = 15
Digits = 2
Final Result = 17
Prime """
#solution
""" n=int(input("Enter the n :: "))
mul=1
temp=n
rev=0
sum=0
while n>0:
    digit=n%10
    sum+=digit
    mul*=digit
    rev=(rev*10)+digit
    n=n//10

print("Product = ",mul)
print("sum = ",sum)
diff=abs(mul-sum)
print("Difference = ",diff)
count=0
l=len(str(diff))
print("Digit =",l)
final=l+diff
print("Final = ",final)
if final<-1:
    print("Not Prime")
else:
    for i in range(2,final//2):
        if final%i:
            print("Not Prime")
            break
        else:
            print("prime") """



#3
""" 3. Perfect Number Reward System

A gaming company rewards users if entered number is a Perfect Number.

(Perfect Number = sum of proper factors equals number)

Write a program using for-else loop to:

- Find sum of proper factors
- If sum equals number print Reward Unlocked
- Else print Try Again

Input:
6

Output:
Reward Unlocked """
#solution
""" n=int(input("Enter the n :: "))
sum=0
for i in range(1,(n//2)+1):
    if n%i==0:
        sum+=i
if sum==n:
    print("Reward Unlocked")
else:
    print("try again") """
 
#4
""" 4.Unique Digit Security Scanner

A smart locker accepts only numbers whose all digits are unique.

Write a program using for-else loop to:

- Check every digit
- If any repeated digit found reject
- Else accept

Input: 
57294

Output:
Valid Unique Code"""
#solution
n=int(input("Enter the n = "))
i=0
while n>0:
    r=n%10
    r=str(r)
    n=n//10
    m=str(n)
    if r in m:
        print("Rejected")
        break
else:
    print("accept")     
    


#5
""" 5.Number Stability Analyzer

A science lab studies whether digits are in increasing order.

Write a program using for-else loop:

- If every next digit is greater than previous print Stable Number
- Else Unstable Number

Input:
12359

Output:
Stable Number """
#solution
"""n=input("Enter the n = ")
i=1
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)
num=[rev]
for i in num:
    if digit==i:
         """
""" l=len(n)
for i in range(int(n[l-1]),int(n[l-2]),-1):
    while i>=n[0]:
        n[l-1]=n[l-2]
        i-=1
        if n[l-1]==n[l-2]:
            print("un")
            break
else:
    print("JSN") """
    




      

#6
""" 6.
Next Prime Cabin Number Generator

A luxury hotel gives only prime numbered cabins to VIP guests.

Manager enters the last allotted cabin number.
System must find the next available prime cabin number.

Write a program using loops.

Input:
24

Output:
Next Prime Cabin = 29 """
#solution
 
""" n=int(input("Enter a number: "))
while True:
    n=n+1
    if n<=1:
        continue
    else:
        x=0
        i=2
        while i<n//2:
            if n%i==0:
                x=1
            i+=1    
        if x==0:
            break
print("Next prime cabin = ",n) """

#7
""" 7.
 Alternate Digit Prime Checker

A math lab adds alternate digits from right side.

Write a program to:

- Find sum of alternate digits
- Check whether sum is Prime or Not

Input:
12345

Output:
Alternate Sum = 9
Not Prime """
#solution

'''n=int(input("Enter the n::"))
sum=0
while n>0:
    digit=n%10
    sum+=digit
    n=n//100 '''
print("Alternate sum =",sum)

#8
""" 8.
 ATM Note Counter

A bank ATM dispenses ₹100 notes.

Write a program to:

- Read withdrawal amount
- Count how many ₹100 notes needed using loop

Input:
700

Output:
Notes = 7 """
#solution
""" n=int(input("Enter the n::"))
while True:
    note=n//100
    break
print("Notes = ",note) """


#9
""" 9.
 Bike Service Kilometer Checker

A bike needs service every 3000 km.

Write a program to:

- Read travelled kilometers
- Print every service checkpoint till entered km

Input:
10000

Output:
3000 6000 9000 """
#solution
""" n=int(input("Enter the n::"))
if n<1:
    print("Invalid suntax")
elif n<2999:
    print("No Need to service")
else:
    for i in range(3000,n,3000):
        print(i,end=" ")
 """
#10

""" 10.
Lift Mode Operation – Advanced Smart Elevator System

A smart building elevator works in multiple intelligent modes based on the mode number entered by the control panel.
The system must automatically execute floor movement instructions using loops.

Write a program:

- If mode = 1
  Normal Up Mode activated.
  Read current floor and destination floor.
  Print all floors from current to destination in ascending order.

- Else if mode = 2
  Down Mode activated.
  Read current floor and destination floor.
  Print all floors from current to destination in descending order.

- Else if mode = 3
  Energy Saving Mode activated.
  Read destination floor.
  Lift starts from ground floor (0) and stops only on alternate floors till destination.

- Else
  Emergency Mode activated.
  Print "Emergency Alarm" 4 times using loop.

Input:
3
6

Output:
0 2 4 6


Input:
1
2
7

Output:
2 3 4 5 6 7


Input:
2
8
3

Output:
8 7 6 5 4 3


Input:
5

Output:
Emergency Alarm
Emergency Alarm
Emergency Alarm
Emergency Alarm """
#solution
""" c=int(input("Enter the current::"))
d=int(input("Enter the destination::"))
mode=int(input("Enter the mode::"))
if mode==1:
    for i in range(c,d+1):
        print(i)
elif mode==2:
    for i in range(c,d+1,-1):
        print(i)
elif mode==3:
    for i in range(0,d+1,2):
        print(i)
else:
    print("Emergency Alarm") """
