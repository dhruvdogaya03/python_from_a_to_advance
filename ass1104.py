#1
""" Assignment 1: Speed Calculator

Write a Python program that:

Accepts distance (in km) and time (in hours).
Calculates speed.

Input:
Distance = 120
Time = 2

Output:
Speed = 60 km/h """
#solution
""" dis=int(input("Enter the Distance : "))
t=int(input("Enter the Time : "))
spe=dis/t
print("Speed = ",spe,"km/h") """
#2
"""
----------------------------------------
Assignment 2: Salary Calculator

Write a Python program that:

Accepts daily wage and number of days.
Calculates total salary.

Input:
Daily wage = 500
Days = 26 

Output:
Salary = 13000"""
#solution
""" Daily_wage=int(input("Enter the Daily wage : "))
Days=int(input("Enter the Days"))
Salary=Daily_wage*Days
print("Salary = ",Salary) """

#3
""" ----------------------------------------------
Assignment 3: Electricity Bill Calculator

Write a Python program that:

Accepts number of units.
Calculates bill (₹6 per unit).

Input:
Units = 100

Output:
Bill = 600
------------------------------------------ """
#solve
""" unit=int(input("Enter the Units : "))
bill=6*unit
print("Bill = ",bill) """
#4
""" Assignment 4: Area of Rectangle

Write a Python program that:

Accepts length and breadth.
Calculates area.

Input:
Length = 10
Breadth = 5

Output:
Area = 50 
------------------------------------------------"""
#solve
""" l=int(input("Enter the length "))
b=int(input("Enter the breadth "))
area=l*b
print("Area of Rectangle = ",area) """

#5
""" Assignment 5: Average Marks Calculator

Write a Python program that:

Accepts marks of 3 subjects.
Calculates average.

Input:
Marks = 80, 90, 70

Output:
Average = 80.0 """
#solution
""" p=int(input("Enter the marks of physics "))
c=int(input("Enter the marks of chemistry"))
m=int(input("Enter the marks of maths"))
print("Marks = ",p,c,m)
ave=(p+c+m)/3
print("Average = ",ave) """
#6
""" ------------------------------------------------------------
Assignment 6: Discount Calculator

Write a Python program that:

Accepts total amount.
Calculates 10% discount and final price.

Input:
Amount = 1000

Output:
Discount = 100
Final = 900 """
#solution
""" Amount=int(input("Enter the Amount "))
p=10/100*Amount
print("Dicount = ",p)
fin=Amount-p
print("Final = ",fin) """
#6
"""----------------------------------------------------------------
Assignment 7: Circle Area Calculator

Write a Python program that:

Accepts radius.
Calculates area of circle.

Input:
Radius = 7

Output:
Area = 153.86 """
#solution
""" r=int(input("Enter the raduis of cirlce "))
print("Radius = ",r)
a=3.14*r*r
print("Area = ",a)
 """
#8
""" ------------------------------------------------------------------------
Assignment 8: Data Storage Converter

Write a Python program that:

Accepts value in MB.
Converts into GB.

Input:
MB = 2048

Output:
GB = 2.0 """
#sloution
""" mb=int(input("Enter the Mb : "))
gb=mb/1000
print("GB = ",gb)
 """
#9
""" ----------------------------------------------------------------------
Assignment 9: Fuel Cost Calculator

Write a Python program that:

Accepts distance (km), mileage (km/litre), and petrol price.
Calculates total fuel cost.

Input:
Distance = 100
Mileage = 20
Petrol Price = 100

Output:
Cost = 500 """
#solution 
""" D=int(input("Distance = "))
M=int(input("Mileage = "))
P=int(input("Petrol Price = "))
X=P/M
C=X*D
print("Cost = ",C)
 """
#10
""" Assignment 10: Percentage Calculator

Write a Python program that:

Accepts total marks and obtained marks.
Calculates percentage.

Input:
Total = 500
Obtained = 400

Output:
Percentage = 80% """
#solution
""" o=int(input("Enter the obtained marks :"))
t=int(input("Enter the total marks :"))
p=(o*100)/500
print("Percentage = ",p,"%") """

#11
""" Assignment 11: Time Duration Adder

Write a Python program that:

Accepts hours, minutes, seconds.
Converts into total seconds.

Input:
Hours = 1
Minutes = 2
Seconds = 30

Output:
Total Seconds = 3750 """
#solution
""" h=int(input("Hours = "))
m=int(input("Minutes = "))
s=int(input("Seconds = "))
x=h*3600
y=m*60
print("Total = ",s+x+y) """
#12
""" Assignment 12: Change Return System

Write a Python program that:

Accepts amount.
Calculates ₹100, ₹50, ₹10 notes.

Input:
Amount = 380

Output:
₹100 x 3
₹50 x 1
₹10 x 3 """
#solution
""" a=int(input("Amount = "))
x=int(a/100)
r=a%100
y=int(r/50)
r2=r%50
z=r2/10
print("Rs 100 *",x)
print("RS 50 * ",y)
print("RS 10 * ",z)
 """

#13
""" 
Assignment 13: Compound Interest Calculator

Write a Python program that:

Accepts principal, rate, and time.
Calculates compound interest.

Input:
Principal = 1000
Rate = 10
Time = 2

Output:
Amount = 1210.0
Compound Interest = 210.0 """
#solution
""" p=int(input("Enter the Principal "))
r=int(input("Enter the rate "))
t=int(input("Ennter the time "))
ci=(p*(1+(r/100))**t)-p
x=p+ci
print("Amount = ",x)
print("Compound interest",ci) """
#14
""" Assignment 14: Simple Profit or Loss Calculator

Write a Python program that:

Accepts cost price and selling price.
Calculates profit/loss and percentage.

Input:
Cost Price = 1000
Selling Price = 1200

Output:
Profit = 200
Profit % = 20.0 """
#solution
""" c=int(input("cost price = "))
s=int(input("Selling price = "))
p=s-c
print("Profite = ",p)
per=(p*100)/c
print("Profit %",per)
 """
#15

""" Assignment 15: Average Speed for Multiple Trips

Write a Python program that:

Accepts distance1, time1, distance2, time2.
Calculates average speed.

Input:
Distance1 = 60
Time1 = 1
Distance2 = 40
Time2 = 1

Output:
Average Speed = 50 km/h """
#solution
distance1=int(input("Enter the first distance "))
time1=int(input("Enter the first time "))
distance2=int(input("Enter the second distance "))
time2=int(input("Enter the second time "))
ave=(distance1+distance2)/(time1+time2)
print("Average speed = ",ave)