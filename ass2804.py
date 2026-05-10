#done bgy alternative  
#1
""" 1. Prime Security Code Checker

A high-security research lab uses numeric passcodes to unlock restricted doors. To improve security,
 only prime numbers are accepted because they have exactly two factors and are harder to predict using common patterns.

When an employee enters a code, the system must verify whether the number is prime. If yes, access is granted; otherwise, access is denied.

Write a program to check whether the entered number is Prime or Not Prime.

Input:
29

Output:
Prime Number """
#solution
""" n=int(input("Enter the n = "))
if n<1:
    print("Not Prime")
else:
    for i in range(2,(n//2)+1):
        if n%i==0:
            print("Not Prime")
            break
    else:
        print("Prime ")
     """
""" n=int(input("Enter  the n == "))
i=0
if n<1:
    print("Not Prime")
else:
    #i=0
    while  n//2>i:
        i+=1
        if n%i==0:
            print("Not Primmee")
        
        else:
            print("Primme") """
#2
""" 2. Next Prime ID Generator

A multinational company auto-generates employee IDs in numeric sequence.
 Due to internal policy, only prime numbered IDs are assigned to new premium employees.

The HR manager enters the current last issued ID, and the software must search forward to find the next available prime number ID.

Write a program to find the first prime number after n.

Input:
14

Output:
Next Prime = 17 """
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
print("Next prime = ",n)  """






#3
""" 3. Composite Number Detector

A product testing company labels batch numbers as risky if they have more than two factors. Such numbers are known as composite numbers and indicate repeated grouping patterns.

The quality control officer enters a batch number, and the software checks whether it is Composite or Not.

Write a program to check whether a number is Composite or Not.

Input:
12

Output:
Composite Number """
#solution
""" n=int(input("Enter the n = "))
if n<1:
    print("Not composite")
else:
    for i in range(2,(n//2)+1):
        if n%i==0:
            print("composite Number")
            break
    else:
        print("Not composite ") """
#4
""" 4. Prime Security Code Checker – Advanced

A high-security lab accepts only prime numbered access codes.

When a user enters a number, the software must:

- Check whether number is prime
- If prime, print next immediate prime number
- If not prime, print previous immediate prime number

Write a program using loops only.

Input:
29

Output:
Prime Number
Next Prime = 31 """
#solution

n=int(input("Enter the n = "))
temp=n
temp2=n
isprime=True
if n<1:
    print("Not Prime")
else:
    for i in range(2,(n//2)+1):
        if n%i==0:
            isprime=False
            print("  Not Prime")
            break
    else:
        isprime=True
        print("Prime ")
print(isprime)                                 
if isprime:
    while True:
        temp=temp+1
        if temp<=1:
            continue
        else:
            flag=True
            i=2
            while i<temp//2:
                if temp%i==0:
                   flag=False
                i+=1    
            if flag==True:
               break
    print("Next prime = ",temp)
else :
    while True:
        temp2=temp2-1
        if temp<=1:
            continue
        else:
            flag=True
            i=2
            while i<temp2//2:
                if temp2%i==0:
                   flag=False
                i+=1    
            if flag==True:
               break
    print("prevoius prime = ",temp2)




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
print("Next prime = ",n) """

"""if x:
    while True:
        num=x+1
        if num<=1:
            continue
        else:
            x=True
            i=2
            while i<n//2:
                if n%i==0:
                    x=False
                i+=1    
            if x==True:
                break
print("Next prime = ",num)   """ 


""" print(x)
if True:
    while True:
        n=n+1
        if n<=1:
            continue
        else:
            x1=True
            i=2
            while i<n//2:
                if n%i==0:
                    x1=False
                i+=1    
            if x1==True:
                print("Next prime = ",n)
                break
            n+=1
           # print("Next prime = ",n)



else:

    n=n-1
    temp=temp-1
    x2=True
    i=2
    while i<=temp//2:
            if temp%i==0:
                x2=False
            i+=1
        if x2==True:
            print("prevoius prime no",temp) 
            break
        
        temp-=1    
#print("prevoius prime no",temp)      """ 
""" if x:
    num=n+1
    while True:
        x=True
        i=2
        while i<num//2:
            if n%i==0:
                x=False
                break
            i+=1
        if x:
            print("The Next Prime No = ",n)
            break
        else:
            n+=1
else:
    num=n-1
    while num>1:
        x=True
        i=2
        while i<n//2:
            if num%i==0:
                x=False
            break
        i+=1
        if x:
            print("THe Prevoius Prime no = ",n)
            break
        else:
            num-=1 """

  







         
#5
""" 5. Next Prime ID Generator – Smart Version

A company gives prime numbered employee IDs to premium staff.

Manager enters current ID.
System must:

- Find next prime number after current ID
- Find difference between current ID and next prime

Write a program using loops.

Input:
20

Output:
Next Prime ID = 23
Gap = 3 """
#solution
""" n=int(input("Enter a number: "))
temp=n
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
print("Next prime = ",n)
gap=n-temp
print("Gap = ",gap) """

#6
""" 6. Composite Number Detector – Risk Version

A product company marks composite numbers as risky.

User enters a number.
System must:

- Check Composite or Not
- Count total factors
- Print smallest factor other than 1

Input:
12

Output:
Composite Number
Factors Count = 6
Smallest Factor = 2 """
#solution
""" n=int(input("Enter the n = "))
temp=n
s=9
if n<1:
    print("Not composite")
else:
    for i in range(2,(n//2)+1):
        if n%i==0:
            print("composite Number :",n)
            break
    else:
        print("Not composite ")
count=0        
for i in range(1,n+1):
    if n%i==0:
       # print(i,end="")
        count+=1   
print("Factor count =",count)
for i in range(2,temp//2+1):
    if temp%i==0 :
        s=i
        break
    
print("Smallest factor = ",s)
 """



#7
""" 7.
 Prime Sum Lucky Number

A lottery app checks if sum of digits is prime.

Write a program to:

- Find sum of digits
- If prime print Lucky Number
- Else Normal Number

Input:
4528

Output:
Sum = 19
Lucky Number """
#solution
""" n=int(input("Enter the n = "))
i=0
sum=0
while n>0:
    digit=n%10
    sum+=digit
    n=n//10
print("sum=",sum)

if sum<-1:
    print("Not Lucky")
else:
    for i in range(2,(sum//2)+1):
        if sum%i==0:
            print("Not Lucky")
            break
    else:
        print("Lucky ") """

#8
""" 8. Largest Smallest Sum Prime Checker

A number analyzer finds largest and smallest digit.

Write a program to:

- Find largest digit
- Find smallest digit
- Find sum of both
- Check whether sum is Prime or Not

Input:
57294

Output:
Largest = 9
Smallest = 2
Sum = 11
Prime """
#solutiom
""" n=int(input("Enter the n = "))
temp=n
dhruv=temp
l=0
i=0
while n>0:
    digit=n%10
    if digit>l:
        l=digit
    n=n//10
print("Largest = ",l)
s=9
while temp>0:
    num=temp%10
    if num<s:
        s=num
    temp=temp//10
print("smallest = ",s)
print("sum = ",l+s)
p=l+s
if p<1:
    print("Not Prime")
else:
    for i in range(2,(p//2)+1):
        if p%i==0:
            print("Not Prime")
            break
    else:
        print("Prime ") """

#9
""" 9.Even Odd Difference Prime System

A smart scanner counts even and odd digits.

Write a program to:

- Count even digits
- Count odd digits
- Find difference
- Check whether difference is Prime or Not

Input:
123456

Output:
Even Count = 3
Odd Count = 3
Difference = 0
Not Prime """
#solution
""" n=int(input("Enter the n = "))
temp=n
dhruv=temp
EvenCount=0
OddCount=0
i=0
while n>0:
    digit=n%10
    if digit%2==0:
        EvenCount+=1
    else:
        OddCount+=1
    n=n//10
print("EvenCount =",EvenCount)
print("Oddcount = ",OddCount)
diff=abs(EvenCount-OddCount)
print("Difference = ",diff)
for i in range(2,(diff//2)+1):
    if diff%i==0:
        print("Not Prime")
        break
    else:
        print("Prime") """ 


#10
""" 10.Zero Count Prime Scanner

A banking system checks account numbers.

Write a program to:

- Count zero digits
- Find sum of digits
- Add zero count and sum
- Multiply by smallest digit
- Check whether final result is Prime or Not

Input:
908406

Output:
Zero Count = 2
Sum = 27
Smallest Digit = 0
Final Result = 0
Not Prime """
#solution
""" n=int(input("Enter the n = "))
temp=n
count=0
sum=0
while n>0:
    digit=n%10
    if digit==0:
        count+=1
    else:
        sum+=digit

    n=n//10
print("Zero counter",count)
print("sum = ",sum)
sum2=count+sum
s=9
while temp>0:
    num=temp%10
    if num<s:
        s=num
    temp=temp//10
print("smallest no = ",s)
mul=sum2*s
print("Multiplication = ",mul)
if mul==0:
    print("Not Prime")
else:
    for i in range(2,(mul//2)+1):
        if mul%i==0:
            print("Not Prime")
            break
    else:
        print("Prime") """