""" #check a no is a prime or not
n=int(input("Enter n"))
for i in range (2,n//2+1):
  if n%i==0:
    print("Not a prime no")
  else:
    print("PRime no ")     """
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
    print("Try again! Not quite glowing yet.") """
#prime no
""" n=int(input("Enter n"))
sum=0
for i in range(2,n):
    if n%i==0:
      sum=1
      break
if sum==0:
  print("Prime ")
else:
  print("Not Prime")  

import  """



    
""" n=int(input("Enter n"))   
m=int(input("Enter m"))
sum=0
for i in range(n,m):
   for x in range(n,m):
      if i%x==0:
         print(i) 
  
   if i%i==0:
      print(i) """
#print("prime nos bet" ,n,m"=",sum)] 
""" n=int(input("Enter n"))
sum=0
i=1
while i<=n//2:
    if n%i==0:
        sum+=i
    i+=1
if sum==n:
    print("perfect")
else:
    print("Not perfect")   """   
""" n=int(input("Enter n"))
sum=0
for i in range(1,n//2+1):
    if n%i==0:
        sum+=i
    
if sum==n:
    print("perfect")
else:
    print("Not perfect")    
 """
""" n=int(input("Enter n = "))
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)    
 """
""" s=42
#c=int(input("Enter your no : "))
while True:
    c=int(input("Enter your no : "))
     
    if c>s:
        print("To High")
     
    elif s>c:
        print("TO LOw")
    elif c==s:
        print("done") """

""" c=input("Enter your no : ")
if c<8:
    print("done") """
""" attempts=0
while attempts<5:
    password=input("Enter the password = ")
    attempts+=1
    upper_case=False
    upper_digit=False
    for char in password:
        if char.isupper():
            upper_case=True
        if char.isdigit():
            upper_digit=True
    rulesbroken=False
    if len(password)<8:
        print("password must contains 8 digits")
        rulesbroken=True
    if upper_case==False:
        print('password must consists of one capital letter ')
        rulesbroken=True
    if upper_digit==False:
        print("password must contains one digit")
        rulesbroken=True
    if rulesbroken==False:
        print("password is correct")
else:
    print("Too many attempts ")
 """
""" 
balance=1000
choose=input("Enter the choice (withdraw/deposite)").lower()
if choose=='withdraw':
    withd=int(input("Enter the amount that u want to withdraw"))
    if withd>balance:
        print("Insufficiant balance")
    else:
        balance=balance-withd
        print(f"you withdraw the amount of {withd} and your balance is {balance}")
   
elif choose=="deposite":
    depo=int(input("Enter the amount that u want to deposite"))
    balance=balance+depo 
    print(f"you withdraw the amount of {depo} and your balance is {balance}")
else:
    print("exit") """

""" for i in range(1,11):
    if i%2==0:
        continue
    print(i) """
""" n=0
m=10
i=0
while n<m:
    
    n=n+1
    if n%2==0:
        continue
    print(n)
 """
n=int(input("Enter n"))
i=1
k=1
while i<=n:
    print()
    j=1
    while j<=i:
        print(k,end=" ")
        j+=1
        k+=1
    i+=1




