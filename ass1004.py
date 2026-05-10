#1
""" ========================================
Assignment 1: Time Converter
========================================

An event management company is developing a scheduling system. One of the key tasks is converting the duration of events from total seconds (which their sensor system records) into a more human-readable format of hours, minutes, and seconds.

Write a Python program that:
- Accepts the total event duration in seconds as input.
- Calculates how many hours, minutes, and seconds it corresponds to.
- Displays the output in the format:
  Hours: x, Minutes: y, Seconds: z

Sample Input:
Total event duration in seconds: 3672

Sample Output:
Hours: 1, Minutes: 1, Seconds: 12
 """
#solution
sec=int(input("Enter the seconds : "))
h=int(sec/3600)
print("Hours : ",h)

r=sec%3600
m=int(r/60) 
print("Minutes = ",m)
s=r%60
print("Seconds = ",s)


#2
""" ========================================
Assignment 2: Lifetime Calculator
========================================

You are developing a feature for a health and wellness mobile app that helps users understand how long they've been alive in a more tangible way.

Write a Python program that:
- Accepts the user’s age in years as input.
- Calculates the approximate number of:
  Days lived (1 year = 365 days)
  Hours lived
  Minutes lived
- Displays the output in the format:

You've lived approximately:
Days: xxx
Hours: yyy
Minutes: zzz

Sample Input:
Enter your age in years: 18

Sample Output:
You've lived approximately:
Days: 6570
Hours: 157680
Minutes: 9460800 """
#solution
""" age=int(input("Enter your Age : "))
days=age*365
print("Days : ",days)
h=days*24
print("Hours : ",h)
m=h*60
print("Minutes : ",m) """

#3
""" ========================================
Assignment 3: Split the Bill
========================================

You and your friends went out to eat. The bill was quite high and you want to split it evenly.

Write a Python program that:
- Accepts the total bill amount.
- Accepts the number of friends.
- Displays how much each person should pay.

Example:
Total bill = 1250
Friends = 5
Each should pay = 250.0 """
#solution
""" Totalbill=int(input("Enter the Amount : "))
print("Total bill = ",Totalbill)
frd=int(input("Enter the No of Frds : "))
print("Friends = ",frd)
x=Totalbill/frd
print("Ecah should pay = ",x) """

#4
""" ========================================
Assignment 4: Travel Fare Calculator
========================================

A cab company charges ₹15 per kilometer.

Write a Python program that:
- Accepts the number of kilometers traveled.
- Calculates the total fare.
- Displays the result.

Example:
Distance = 20 km
Total fare = ₹300

 """
#solution
""" km=int(input("Enter the Distannce in km"))
print("Distance = ",km)
x=15*km
print("Total fare = ",x)
 """
#5
""" 

========================================
Assignment 5: Shopping Tax Calculator
========================================

Your shopping cart total doesn’t include tax. A 12% GST is applied.

Write a Python program that:
- Accepts the cart total amount.
- Calculates 12% tax.
- Displays the tax and final total amount.

Example:
Cart = ₹2000
Tax = ₹240
Total = ₹2240 """
#solution
""" cart=int(input("Enter the cart"))
print("Cart = ",cart)
Tax=12/100*cart
print("TAx = ",Tax)
Total=cart+Tax
print("Total = ",Total)
 """
#6
""" 
========================================
Assignment 6: Smart Coin Machine
========================================

You insert an amount into a vending machine. It returns coins using the largest denominations possible (₹10 and ₹5).

Write a Python program that:
- Accepts the total amount.
- Calculates how many ₹10 coins and ₹5 coins will be dispensed.
- Displays the result.

Example:
Amount = ₹35
Output = ₹10 x 3, ₹5 x 1 """
#solution
""" Amount=int(input("Enter the Amount"))
Tens_coins=Amount//10
remaining=Amount % 10
Fives_coin=remaining//5
print(f"output = Rs10 *{Tens_coins} Rs5 * {Fives_coin}") """




#7
""" ========================================
Assignment 7: Temperature Converter
========================================

A weather application needs to convert temperature from Celsius to Fahrenheit.

Write a Python program that:
- Accepts temperature in Celsius as input.
- Converts it to Fahrenheit using the formula:
  F = (C × 9/5) + 32
- Displays the result.

Example:
Celsius = 25
Fahrenheit = 77.0 """
#solution
""" cel=float(input("Enter the Tem in celcius"))
fah=(cel*9/5)+32
print("Celsius = ",cel)
print("Fahrenheit = ",fah)
 """

#8
""" 
========================================
Assignment 8: Simple Interest Calculator
========================================

A bank wants to help customers calculate the simple interest on their savings.

Write a Python program that:
- Accepts principal amount, rate of interest, and time (in years) as input.
- Calculates the simple interest using the formula:
  SI = (P × R × T) / 100
- Displays the simple interest.

Example:
Principal = 1000
Rate = 5
Time = 2
Simple Interest = 100.0 """
#solution
""" Principal=int(input("Enter the principal :"))
Rate=int(input("Enter the Rate :"))
Time=int(input("Enter the Time :"))
si=(Principal*Rate* 12*Time)/100
print("Simple Interest = ",si)
TotalPayment=Principal+si
print("Total Payment = ",TotalPayment) """