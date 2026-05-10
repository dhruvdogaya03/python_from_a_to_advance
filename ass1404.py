#1

""" Assignment 1: Restaurant Bill Split

A group of friends went to a restaurant. The restaurant adds GST and service charge to the bill, and then the total is divided equally.

Input:
Total bill amount = 2500
GST = 5%
Service charge = 10%
Number of friends = 4

Expected Output:
Final Bill = 2875.0
Each Person Pays = 718.75

--- """
#solution
""" a=int(input("Enter the bill amount "))
GST=(5/100)*a
sc=(10/100)*a
nof=int(input("Enter the no frds "))
print("Final Bill = ",a+GST+sc)
print("Each Person Pays = ",(a+GST+sc)/nof) """
 # 2 
""" Assignment 2: Mobile EMI Calculation

You purchased a mobile phone using EMI. After paying a down payment, the remaining amount includes interest and is divided into monthly installments.

Input:
Mobile price = 30000
Down payment = 5000
Interest rate = 10%
Months = 10

Expected Output:
Remaining Amount = 25000
Total with Interest = 27500
Monthly EMI = 2750.0

--- """
#solution
mp=int(input("Enter the  price of mobile "))
dp=int(input("Enter the Down Payment "))
ra=mp-dp
ir=int(input("Enter the interset rate : "))
time=int(input("Enter the time "))
si=(mp*ir*(time/12))/100
print("Remaining Amount = ",ra)
print("total with intrest = ",ra+si)
memi=(ra+si)/time
print("Monthly EMI = ",memi)
#3
""" Assignment 3: Student Marks Analysis

A student wants to calculate total marks, average, and percentage from 5 subjects.

Input:
Marks = 78, 85, 90, 88, 80

Expected Output:
Total = 421
Average = 84.2
Percentage = 84.2

--- """
#solution

""" marks = input("Enter the marks (space separated): ")
marks_list = list(map(int, marks.split()))
total = sum(marks_list)
average = total / len(marks_list)
percentage = average  
print("Total =", total)
print("Average =", average)
print("Percentage =", percentage) 
 """
#4
""" Assignment 4: Travel Distance Calculation

A person is traveling at a constant speed. Time is given in hours and minutes. Convert total time into hours and calculate distance.

Input:
Speed = 60 km/hr
Time = 2 hours 30 minutes

Expected Output:
Total Time = 2.5 hours
Distance = 150.0 km

--- """
#solutionn
""" speed=int(input("Speed in km  = "))
t=int(input("time in hours = "))
t2=int(input("time in minutes = "))
time=(t*60)+t2 
dis=speed*time
dis=dis/60
print("Distance = ",dis,"km/hr") """
#5
""" Assignment 5: Salary Breakdown

An employee wants to calculate salary per day and per hour.

Input:
Monthly salary = 36000
Working days = 24
Working hours per day = 8

Expected Output:
Salary per day = 1500.0
Salary per hour = 187.5

--- """
#solution
""" s=int(input("Enter the salary "))
wd=int(input("Enter the working days "))
wh=int(input("Enter the working hours "))
spd=s/wd
print("Salary per day = ",spd)
print("salary per hour ",(s/wd)/wh) """
#6
""" 
Assignment 6: Data Storage Conversion

A user wants to convert data from GB into MB and KB.

Input:
Data = 5 GB

Expected Output:
In MB = 5120.0
In KB = 5242880.0

--- """
#solution 
""" gb=int(input("Enetre the gb "))
print("IN MB = ",gb*1025)
print("IN Kb ",gb*1048576)
 """
#7
""" Assignment 7: Cricket Run Rate

In cricket, overs are given in decimal format (e.g., 48.3 means 48 overs and 3 balls). Convert overs into total balls and calculate run rate.

Input:
Total runs = 275
Overs = 48.3

Expected Output:
Total Balls = 291
Run Rate = 5.67

--- """
#solution
""" run=int(input("Total Runs"))
o=int(input("overs"))  
print("total balls ",o*6)
print("Run Rate = ",run/o*6) """
#8
""" Assignment 8: Compound Interest

A person invests money in a bank that provides compound interest annually.

Input:
Principal = 10000
Rate = 5%
Time = 2 years

Expected Output:
Amount after interest = 11025.0

--- """
#sollution
""" p=int(input("principal= "))
r=int(input("ate % = "))
t=int(input("Time = "))
si=(p*r*t)/100
print("Amount after interst = ",si+p)
 """
#9
""" Assignment 9: Petrol Cost Calculation

You traveled a certain distance. Based on mileage and petrol price, calculate fuel used and total cost.

Input:
Distance = 450 km
Mileage = 15 km/litre
Petrol price = 110/litre

Expected Output:
Petrol Used = 30.0 litres
Total Cost = 3300.0

--- """
#solution
"""d=int(input("Diatance = "))
m=int(input("Mileage = "))
p=int(input("Total price = "))
pu=d/m
print("Petrol used = ",pu)
print("total cost = ",p*d) """
#10
"""Assignment 10: Time Conversion
 
Convert total seconds into hours, minutes, and seconds.

Input:
Total seconds = 7384

Expected Output:
Hours = 2
Minutes = 3
Seconds = 4

--- """
#solution
""" ts=int(input("Enter the Seconds = "))
h=int(ts/3600)
rem=ts%3600
m=int(rem/60)
rem2=rem%60
print("Hours  = ",h)
print("Minutes = ",m)
print("SEconds = ",rem2)
 """
#11

""" Assignment 11: Expression Evaluation

A billing system applies nested calculations with discounts and extra charges using brackets and unary operators.

Input:
50 + (10 * (+(2**3))) / 4 - (-6 % 4)

---
"""
#solution

""" e11=50 + (10 * (+(2**3))) / 4 - (-6 % 4)

print(e11) """
#12
"""
Assignment 12: Expression Evaluation

A gaming score system calculates bonus points using exponent and applies penalties using unary negative values and brackets.

Input:
100 - (20 * (3**2)) + (40 / (+5)) - (-3)

--- """
#solution

""" e12=100 - (20 * (3**2)) + (40 / (+5)) - (-3)
print(e12)
 """

#13
""" Assignment 13: Expression Evaluation

A shopping application applies offers using exponent and grouped calculations with unary adjustments.

Input:
25 + (5 * (6**2) // 3) - (-(8 % 5)) + (+2)

--- """
#solution

""" e13=25 + (5 * (6**2) // 3) - (-(8 % 5)) + (+2)
print(e13)
 """
#114
""" Assignment 14: Expression Evaluation

A travel fare calculator computes total fare using grouped operations, power calculations, and unary adjustments.

Input:
(80 / (4 * 2)) * (+(2**2)) + 15 - (-(9 % 2))

--- """
#solution

""" e14=(80 / (4 * 2)) * (+(2**2)) + 15 - (-(9 % 2))
print(e14)
 """

#15
""" Assignment 15: Expression Evaluation

An electricity billing system uses nested brackets, exponent-based scaling, and unary corrections.

Input:
60 + (12 * (2**3) // (+(4))) - (-(10 % 3))

--- """
#solution

""" e15=60 + (12 * (2**3) // (+(4))) - (-(10 % 3))
print(e15) """

#16
""" Assignment 16: Expression Evaluation

A performance evaluation system calculates final score using grouped operations, exponent, division, and unary adjustments.

Input:
45 + (15 * (2**2)) - (20 / (+(5))) + (-(7 % 3))

--- """
#solution

e16=45 + (15 * (2**2)) - (20 / (+(5))) + (-(7 % 3))
print(e16)