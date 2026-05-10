#NOTE: Complete all the following assignments using Nested if-else statements only.
#1
""" 
1. A bank wants to automate its loan approval process. The system should take salary, 
credit score, and number of existing loans as input. If the salary is greater than or equal to 30000, 
then it should check the credit score. If the credit score is greater than or equal to 750,
 the loan should be approved. Otherwise, it should check the number of existing loans. 
If the existing loans are less than 2, the loan should be conditionally approved; otherwise, it should be rejected. 
If the salary is less than 30000, the loan should be rejected. Display the final loan status.

Input:
Salary = 40000
Credit Score = 720
Existing Loans = 1

Output:
Loan Status = Conditional Approval """
#solutioon
""" salary=int(input("salary = "))
credit = int (input("Credit score = "))
el=int(input("Exisiting Loans = "))
if salary>=30000:
    if credit>=750:
        print("Loan Approved ")
    else:
       if el<=2:
           print("conditionally approved")
else :
    print("Loan is rejected ")
 """
#2
""" 2. An e-commerce website provides discounts based on the cart value and user type. 
The system should take cart value and user type (premium or regular) as input.
 If the cart value is greater than or equal to 5000, then check the user type. If the user is premium,
 apply a 20% discount; otherwise, apply a 10% discount. If the cart value is less than 5000, 
then check if it is greater than or equal to 2000. If yes, apply a 5% discount; otherwise, 
no discount is applied. Display the final payable amount.

Input:
Cart Value = 6000
User Type = Premium

Output:
Final Amount = 4800 """
#solution
""" usertype=input("Enter the user type (premium or regular) : ").lower()
cartvalue=int(input("Enter the cart value "))
pre=(20/100)*cartvalue
reg=(10/100)*cartvalue
dis=(5/100)*cartvalue
if cartvalue>=5000:
    if usertype=="premium":
        print("Final Amount = ",cartvalue-pre)
    else:
        print("Final Amount = ",cartvalue-reg)
else:
    if cartvalue>=2000:
        print("Total Amount = ",cartvalue-dis)
    else:
        print("No Discount ")  """          

#3
""" 3. A smart electricity monitoring system categorizes usage levels for better energy management. 
The system should take the number of units consumed as input. If the units are greater than or equal to 100, then check further.
 If the units are greater than or equal to 300, assign "High Usage". Otherwise, check again. 
If the units are greater than or equal to 200, assign "Moderate Usage"; otherwise, assign "Normal Usage".
 If the units are less than 100, assign "Low Usage". Display the usage category.

Input:
Units = 220

Output:
Usage Category = Moderate Usage """
#solution
""" units=int(input("Units = "))
if units>100:
    if units>=300:
        print("High usage ")
    else:
        if units<300  and units>200:
                 print("Moderate usage ")
        else:
                  print("Normal usage ")

else:
    print("Low usage ")  """           

#4
""" 4. A gym provides personalized plans based on age, weight, and fitness goal. 
The system should take age, weight, and goal (weight loss or muscle gain) as input.
 If the age is greater than or equal to 18, then check the weight. If the weight is greater than or
 equal to 80, then check the goal. If the goal is "weight loss", assign "Cardio Plan"; otherwise, assign 
"Strength Plan". If the weight is less than 80, assign "General Fitness Plan". If the age is less than 18, display
 "Not Allowed". Display the recommended plan.

Input:
Age = 25
Weight = 85
Goal = weight loss

Output:
Plan = Cardio Plan """
#solution
""" age=int(input("Age = "))
weight=int(input("Weight = "))
goal=input("Enter your goal  (weight loss or muscle gain) : ").lower()
if age>=18:
    if weight>=80:
        if goal=="weight loss":
            print("Cardio Plan ")
    else:
        print("need to gain weight ")        
else:
    print("Not Allowed ") """            

#5
""" 5. An ATM system processes withdrawal requests. The system should take account balance,
 withdrawal amount, and PIN status (correct or incorrect) as input. If the balance is 
greater than or equal to the withdrawal amount, then check the withdrawal limit. 
If the withdrawal amount is less than or equal to 10000, then check the PIN.
 If the PIN is correct, display "Transaction Successful"; otherwise, display "Invalid PIN". 
If the withdrawal amount exceeds 10000, display "Limit Exceeded". If the balance is less than the
 withdrawal amount, display "Insufficient Balance".

Input:
Balance = 20000
Withdrawal Amount = 8000
PIN = correct

Output:
Transaction Successful """
#solution
""" balance=int(input("Balance = "))
wa=int(input("Withdrawal Amount = "))
pin=int(input("PIN = "))
PIN=1234
if balance>=wa:
   if wa<=10000:
    if pin==PIN:
        print("Transaction Successful ")
    else:
       print("Invalid PIN ")
   else:
      print("Limit Exceeded ")     
else:
   print("INsufficient Balance ") """

#6

""" 6. A movie theatre calculates ticket prices based on age, show time, and day type.
 The system should take age, show time (morning/evening), and day type (weekday/weekend) as input. 
If the age is less than 18, then check the show time. If the show time is morning, ticket price is 100; otherwise, ticket price is 150.
 If the age is 18 or above, then check the show time. If the show time is evening, 
then check the day type. If it is weekend, ticket price is 300; otherwise, 250.
 If the show time is not evening, ticket price is 200. Display the ticket price.

Input:
Age = 25
Show Time = evening
Day = weekend

Output:
Ticket Price = 300 """
#solution
""" age=int(input("Age = "))
st=input("Enter the showtime (morning/evening) ").lower()
day=input("Enter the type (weekday/weekend) ").lower()
if age<=18:
    if st=="morning":
        print("Ticket price = 100")
    else:
        print("Ticket price = 150 ")
else:
    if st=="evening":
        if day=="weekend":
            print("Ticket price = 300") 
        else:
            print("Ticket price = 250")       
    else:
        print("Ticket Price = 200") """

#7

""" 7. A company calculates employee bonuses based on experience,
 performance rating, and salary. The system should take experience (in years), rating, and salary as input. 
If the experience is greater than or equal to 5, then check the rating. If the rating is greater than or equal to 4, then check the salary.
 If the salary is less than 50000, assign a 20% bonus; otherwise, assign a 10% bonus. If the rating is less than 4, assign a 5% bonus.
 If the experience is less than 5, no bonus is given. Display the bonus amount.

Input:
Experience = 6
Rating = 4
Salary = 40000

Output:
Bonus = 8000 """
#solution 
""" E=int(input("Experince = "))
r=int(input("Rating = "))
s=int(input("Salary = "))
if E>=5:
    if r>=4:
        if s<50000:
            print("Bonus ",(20/100)*s)
        else:
            print("Bonus = ",(10/100)*s)    
    else:
        if r<4:
            print("Bonus = ",(5/100)*s)            
else:
    print("No Bonus ") """

#8
""" 8. A warehouse management system needs to identify the highest stock level among six different storage units to prioritize dispatch.
 The system should take the quantity of items stored in six units as input. It should compare all six values using nested conditions
 and determine which unit has the maximum stock. Display the highest stock value among all six units.

Input:
Unit1 = 120
Unit2 = 450
Unit3 = 300
Unit4 = 275
Unit5 = 500
Unit6 = 390

Output:
Highest Stock = 500 """
#solution
a=int(input("Unit 1 = "))
b=int(input("Unit 2 = "))
c=int(input("Unit 3 = "))
d=int(input("Unit 4 = "))
e=int(input("Unit 5 = "))
f=int(input("Unit 6 = "))
""" if a>b:
    if a>c:
        if a>d:
            if a>e:
                if a>f:
                    print("a is greater ",a)
                else:
                    print("f is greater ",f)
            else:
                if e>f:
                    print("e is greater ",e,) 
                else:
                    print("f is greater ",f)
        else:
            if d>e:
                if d>f:
                    print("d id greater ",d)
                else:
                    print("f is greater ",f)
            else:
                print("e is greater ",e)
    else:
        if c>d:
            if c>e:
                if c>f:
                    print("c is greater",c)
                else:
                    print("f is greater ",f)   
            else:
                print("e is greater ",e)
        else:
            print("d is greater",d)
else:
    if b>c:
        if b>d:
            if b>e:
                if b>f:
                    print("b is greater",b)
                else:
                    print("f is greater ",f)
            else:
                print("e is greater",e)
        else:
            print("d is greater",d)
    else:
        print("c is greater ",c) 

                

 """
if a>b and a>c and a>d and a>e and a>f:
    print("A is greatest",a)
elif b>c and b>d and b>e and b>f:
    print("B is greatest ",b)
elif c>d and c>e and c>f :
    print("C is greatest",c)
elif d>e and d>f:
    print("d is greatest",d)
elif e>f:
    print("e is greatest",e)
else:
    print("f is greatest ",f)                