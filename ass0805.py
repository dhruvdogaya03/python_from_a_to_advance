#1
""" 1)	WAP to find out the sum of all integer between 100 and 200 which are divisible by 9 """
#solution1
""" sum=0
for i in range(100,201):
    if i%9==0:
        sum+=i
print(sum) """

#2
""" 2)	WAP to print Square, Cube and Square Root of all numbers from 1 to N """
#solution2 
#import math
""" n=int(input("Enter the N = "))
#for i in range(1,n+1): 
print(" 1.Square of number ")
print("2.Square root")
print("Cube of Number")
choice=int(input("Enter the choice = "))
match choice:
        case 1:
            for i in range(1,n+1):
                x=i*i
                print(x,end=" ")
        case 2:
            for i in range(1,n+1):
                print("Square Root of ",i,"=",math.sqrt(i))
        case 3:
            for i in range(1,n+1):
                 y=i**3
                 print(f"The cube if {i} is {y}") """
            
 #3                
""" 3)	WAP to find out all the leap years between two entered years """
#solution3
""" x=int(input("Enter the first number :"))
y=int(input("Enter the second number : "))
for i in range(x,y+1):
    if i%100==0:
        if i%400==0:
            print(i)
    else:
       if  i%4==0:
           print(i)
 """
       
#4
""" 4)
1
00
111
0000
11111 """
#solution4
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    j=1
    while j<=i:
        if i%2==0:
            print("0",end="")
        else:
            print("1",end="")
        j+=1
    i+=1 """

#solution  5 
""" 5)
A
AB
ABC
ABCD
ABCDE """
#solution 6 
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    j=1
    ch=65
    while j<=i:
        print(chr(ch),end="")
        ch+=1
        j+=1
        
    i+=1
 """
#6
""" 6)
a
ab
abc
abcd
abcde """
#solution 6
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    j=1
    ch=55
    while j<=i:
        print(chr(ch),end="")
        ch+=1
        j+=1
        
    i+=1 """
#7
""" 7.
enter n6
     *
    **
   ***
  ****
 *****
****** """
#solution 7 
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    space=1
    while space<=n-i:
        print(" ",end="")
        space+=1
    x=1
    while x<=i:
        print("*",end="")
        x=x+1
    i+=1
 """
#8
""" 8.
enter n6
 654321
  65432
   6543
    654
     65 """
#solution 8 
n=int(input("Enter the n = "))
i=1
while i<n:
    print()
    space=0
    while space <i:
        print(" ",end="")
        space+=1
    j=n
    while j>=i:
        print(j,end="")
        j-=1
    i+=1

#9
""" 9.
    1
   10
  101
 1010
10101 """
#solution9
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    space=1
    while space<=n-i:
        print(" ",end="")
        space+=1
    j=1
    while j<=i:
        if j%2==0:
            print('0',end="")
        else:
            print("1",end="")
        j+=1
    i+=1    """ 
#10
""" 
10.
enter number6
0
0 1
0 1 2
0 1 2 3
0 1 2 3 4 """
#solution10
""" n=int(input("Enter the n = "))
i=1
while i<=n:
    print()
    j=0
    while j<i:
        print(j,end="")
        j+=1
    i+=1
 """
