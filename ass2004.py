#1
""" 1. Electricity Department Billing System


The electricity department of a city wants to automate the monthly bill generation process for its customers. The bill is calculated based on slab-wise unit consumption:

* First 100 units are charged at ₹5 per unit
* Next 100 units (101–200) are charged at ₹7 per unit
* Units above 200 are charged at ₹10 per unit

Write a Python program to calculate the total electricity bill based on the number of units consumed.

Input:
Enter units consumed: 250

Output:
Total Electricity Bill: ₹1950
 """
#solution 
""" units=int(input("Enter units consumed = "))
if units<=100:
    v1=(units*5)
    print("Total Electricity Bill:",v1)
elif units<=200:
    v2=((units-100)*7)+(100*5)
    print("Total Electricity Bill:",v2)
elif units>200:
    v3=((units-200)*10)+(100*5)+(100*7)
    print("Total Electricity Bill:",v3)
 """
#2
""" 2. College Result Processing System


A college wants to generate grades for students automatically based on their marks in an exam. The grading criteria are as follows:

* 90 and above → Grade A
* 75 to 89 → Grade B
* 60 to 74 → Grade C
* 50 to 59 → Grade D
* Below 50 → Fail

Write a Python program to display the grade of a student.

Input:
Enter marks: 67

Output:
Grade: C """
#solution
""" marks=int(input("Enter marks = "))
if marks>=90:
    print("Grade A")
elif 75<marks<89:
    print("Grade B")    
elif 60<marks<74:
    print("Grade c") 
elif 50<marks<59:
    print("Grade D")
elif marks<50:
    print("FAil")
 """
#3

""" 3. Income Tax Department System

The Income Tax Department needs a system to calculate tax payable by citizens based on their annual income:

* Up to ₹2,50,000 → No tax
* ₹2,50,001 to ₹5,00,000 → 5% tax
* ₹5,00,001 to ₹10,00,000 → 20% tax
* Above ₹10,00,000 → 30% tax

Write a Python program to calculate the tax amount.

Input:
Enter annual income: 800000

Output:
Tax Payable: ₹110000 """
#solution
""" ai=int(input("Enter the annual income : "))
a=(5/100)*ai
b=(20/100)*ai
c=(30/100)*ai
if ai<250000:
    print("No tax")
elif 250000<ai<500000:
    print("Tax Payable:",ai+a)
elif 500001<ai<1000000:
    print("Tax Payable:",ai+b) 
elif ai>1000000:
    print("Tax Payable:",ai+c)   """      

#4
""" 4. E-Commerce Discount Engine


An online shopping platform provides discounts to customers based on their total purchase amount:

* Above ₹5000 → 20% discount
* ₹2000 to ₹5000 → 10% discount
* Below ₹2000 → 5% discount

Write a Python program to calculate the final amount after discount.

Input:
Enter purchase amount: 4500

Output:
Final Amount: ₹4050 """
#solution
""" am=int(input("Enter purchase amount : "))
a=(20/100)*am
b=(10/100)*am
c=(5/100)*am
if am>5000:
    print("Final Amount:",am-a)
elif 2000<am<5000:
    print("Final Amount:",am-b)
elif am<2000:
    print("Final Amount:",am-c) """

#5
""" 5. Cinema Ticket Booking System


A cinema hall charges ticket prices based on the age of the customer:

* Children (below 12 years) → ₹100
* Adults (12 to 60 years) → ₹200
* Senior citizens (above 60 years) → ₹150

Write a Python program to determine the ticket price.

Input:
Enter age: 10

Output:
Ticket Price: ₹100 """
#solution
""" age=int(input("Enter age = "))
if age<12:
    print("Ticket Price:",100)
elif 12<age<60:
    print("Ticket Price:",200)
elif age>60:
    print("Ticket Price:",150)
 """

#6
""" 6. Company Bonus Distribution System


A company wants to calculate bonuses for employees based on their years of experience:

* More than 10 years → 20% bonus
* 5 to 10 years → 10% bonus
* 2 to 5 years → 5% bonus
* Less than 2 years → No bonus

Write a Python program to calculate the bonus amount.

Input:
Enter salary: 50000
Enter years of experience: 6

Output:
Bonus Amount: ₹5000 """
#solution
""" s=int(input("Enter Salary : "))
e=int(input("Enter your experience : "))
if e>10:
    print("Bonus Amount:",(20/100)*s)
elif 5<e<10:
    print("Bonus Amount:",(10/100)*s)
elif 2<e<5:
    print("Bonus Amount:",(5/100)*s)
else:
    print("No Bonus")    """ 

#7
""" 7. Banking Withdrawal Limit System


A bank wants to set withdrawal limits based on the available account balance:

* Balance less than ₹1000 → Withdrawal not allowed
* ₹1000 to ₹5000 → Maximum withdrawal ₹1000
* Above ₹5000 → Maximum withdrawal ₹5000

Write a Python program to display the withdrawal limit.

Input:
Enter account balance: 3500

Output:
Maximum Withdrawal Limit: ₹1000 """
#solution
""" b=int(input("Enter account balance: "))
if b<1000:
    print("Withdrawal not allowed")
elif 1000<b<5000:
    print("Maximum withdrawal ₹1000")
elif 5000<b:
    print("Maximum withdrawal ₹5000") """

#8
""" 8. Weather Monitoring System

A weather monitoring system classifies the weather condition based on temperature:

* Below 0°C → Freezing
* 0°C to 20°C → Cold
* 21°C to 35°C → Warm
* Above 35°C → Hot

Write a Python program to classify the weather.

Input:
Enter temperature: 38

Output:
Weather Condition: Hot """
#solution
""" t=int(input("Enter temperature in celsius :"))
if t<0:
    print("Freezing")
elif 0<t<20:
    print("Cold")
elif 21<t<35:
    print("Warm") 
else:
    print("Hot ")  """          

#9
""" 9. Student Attendance Eligibility System

A college determines whether a student is eligible to sit for exams based on attendance percentage:

* 75% and above → Eligible
* 60% to 74% → Eligible with warning
* Below 60% → Not eligible

Write a Python program to check eligibility.

Input:
Enter attendance percentage: 58

Output:
Status: Not Eligible
 """
#solution
""" a=int(input("Enter attendance percentage:"))
if a > 75:
    print("Eligible")
elif 60<a<74:
    print("Eligible with warning")
else:
    print("Not Eligible") """    

#10
""" 10. Mobile Data Plan Advisor


A telecom company suggests the most suitable data plan based on a user’s daily data usage:

* More than 3GB/day → Premium Plan
* 1GB to 3GB/day → Standard Plan
* Less than 1GB/day → Basic Plan

Write a Python program to recommend a plan.

Input:
Enter daily data usage: 0.8

Output:
Recommended Plan: Basic Plan """
#solution
""" d=int(input("Enter daily data usage:"))
if d>=3:
    print("Premium Plan")
elif 1<d<3:
    print("Standard Plan ")
else:
    print("Basic Plan") """
#11
""" 11. Railway Ticket Fare System


A railway system calculates ticket fare based on distance and travel class:

* Distance ≤100 km:
  Sleeper → ₹100, AC → ₹200
* Distance 101–500 km:
  Sleeper → ₹300, AC → ₹600
* Distance >500 km:
  Sleeper → ₹500, AC → ₹1000

Write a Python program to calculate ticket fare.

Input:
Enter distance: 350
Enter class: AC

Output:
Total Fare: ₹600
 """
#solution
""" d=int(input("Enter Distance : "))
c=input("Enter the class (Sleeper/AC)").lower()

if d<=100:
    if c=="sleeper":
        print("Total Fare: $100")
    else:
        print("Total Fare: $200")
if 101<d<500:
    if c=="sleeper":
        print("Total Fare: $300")
    else:
        print("Total Fare: $600")        
if d>500:
    if c=="sleeper":
        print("Total Fare: $500")
    else:
        print("Total Fare: $1000") """

#12
""" 12. Restaurant Bill with GST System

A restaurant applies GST based on the total bill amount:

* Up to ₹1000 → 5% GST
* ₹1001 to ₹5000 → 12% GST
* Above ₹5000 → 18% GST
  Additionally, if the bill exceeds ₹3000, a service charge of ₹200 is added.

Write a Python program to calculate the final bill.

Input:
Enter bill amount: 4000

Output:
Final Bill Amount: ₹4680
 """
#solution
""" a=int(input("Enter bill amount : "))
if a<1000:
    print("Final Bill Amount: RS",((5/100)*a)+a)
elif 1001<a<2999:
    print("Final Bill Amount: RS",((12/100)*a)+a)
elif 3000<a<4999:
    print("Final Bill Amount: RS",(((12/100)*a)+a)+200)    
    
elif a>5000:
    print("Final Bill Amount: RS"(((18/100)*a)+a)+200) """

#13
""" 13. Employee Performance Appraisal System


A company evaluates employees based on performance rating (1–5):

* 5 → 25% salary hike
* 4 → 20% salary hike
* 3 → 10% salary hike
* 2 → 5% salary hike
* 1 → No hike
  If salary is below ₹20000 and rating is 4 or above, an additional ₹2000 bonus is given.

Write a Python program to calculate revised salary.

Input:
Enter salary: 18000
Enter rating: 4

Output:
Revised Salary: ₹23600 """
#solutionn
""" s=int(input("Enter salary : "))
r=int(input("Enter the rating (1 - 5): " ))
if r==5:
    print("Revised Salary: ",((25/100)*s)+s)
elif r==4:
    print("Revised Salary: ",((20/100)*s)+s)
elif r==3:
    print("Revised Salary: ",((10/100)*s)+s)
elif r==2:
    print("Revised Salary: ",((5/100)*s)+s)
else:
    print("No hike ") """
#14
""" 14. Online Course Fee System

An online platform offers courses with fixed fees:

* Programming → ₹5000
* Design → ₹4000
* Marketing → ₹3000
  Discount is applied based on user type:
* Student → 20% discount
* Working Professional → 10% discount
* Others → No discount

Write a Python program to calculate final course fee.

Input:
Enter course category: Programming
Enter user type: Student

Output:
Final Course Fee: ₹4000 """
#solution
""" hc=input("Enter course category: ").lower()
u=input("Enter user type: ").lower()
if c=="programming":
    if u=="student":
        print("Final Course Fee: ",(5000-1000))
    elif u=="workingprofessional ":
            print("Final Course Fee: ",4500)
    elif u=="otherprofessional":
            print("No discount")
        

if c=="marketing":
    if u=="student":
        print("Final Course Fee: ",2400)
    elif u=="workingprofessional ":
        print("Final Course Fee: ",2700)
    elif u=="otherprofessional":
        print("No discount")    
        
if c=="design":
    if u=="student":
        print("Final Course Fee: ",3200)
    elif u=="workingprofessional ":
        print("Final Course Fee: ",3600)
    elif u=="otherprofessional":
        print("No discount") 
  """
 #15
""" 15. Smart Parking System

A smart parking system charges based on vehicle type and parking duration:

* Bike → ₹10/hour
* Car → ₹20/hour
* Bus → ₹50/hour
  If parking duration exceeds 5 hours, an additional ₹100 penalty is applied.

Write a Python program to calculate total parking fee.

Input:
Enter vehicle type: Car
Enter hours parked: 6

Output:
Total Parking Fee: ₹220 """
#solution
""" v=input("Enter vehicle type : ").lower()
h=int(input("Enter the hours parked :"))
if v=="bike" and h<=5:
     
     print("Total Parking Fee:",h*10)
elif v=="bike" and h>5:
     print("Total Parking Fee:",(h*10)+100)

if v=="car" and h<=5:
     
     print("Total Parking Fee:",h*20)
elif v=="car" and h>5:
     print("Total Parking Fee:",(h*20)+100)

if v=="bus" and h<=5:
     
     print("Total Parking Fee:",h*50)
elif v=="bus" and h>5:
     print("Total Parking Fee:",(h*50)+100)   """        