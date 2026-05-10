""" 1. Utility Toolkit System

You are developing a Utility Toolkit Application for a small office. Employees use this tool to quickly perform common number operations like checking prime numbers, reversing numbers, etc.

The system should be menu-driven and must continue running until the user selects Exit. All operations should be handled using match-case.

Menu Options:
1 → Check Prime Number
2 → Check Palindrome Number
3 → Reverse a Number
4 → Count Digits
5 → Exit

Sample Run 1:
Input:
Enter your choice: 1
Enter number: 7

Output:
7 is a Prime Number

Sample Run 2:
Input:
Enter your choice: 2
Enter number: 121

Output:
121 is a Palindrome Number

Sample Run 3:
Input:
Enter your choice: 3
Enter number: 456

Output:
Reversed Number is: 654

Sample Run 4:
Input:
Enter your choice: 4
Enter number: 98765

Output:
Total digits: 5

Sample Run 5 (Invalid Choice):
Input:
Enter your choice: 9

Output:
Invalid choice. Please try again.

Sample Run 6 (Exit):
Input:
Enter your choice: 5

Output:
Exiting program... Thank you!

Requirements:

* Use while loop to repeat menu
* Use match-case for decision making
* Handle negative numbers properly
* Use only loops and conditions """
#solution 1 
""" 
print("Menu Options:")
print("1 → Check Prime Number:")
print("2 → Check Palindrome Number")
print("3 → Reverse a Number")
print("4 → Count Digits")
print("5 → Exit")
print()
n=int(input("Enter the Number = "))
temp=n
choice =int(input("EEnter the choice : "))
match choice:
    case 1:
            flag=True
            if n<=0:
                flag=False
            else:
                power=len(str(temp))
                for i in range(2,n//2+1):
                    if n%i==0:
                        flag=True
                        break
                if flag:
                    print()
                    print(n,"is a Prime Number")
                else:
                    print()
                    print(n,"is Not Prime Number")
    case 3:
            rev=0
            power=len(str(temp))
            for i in range(power):
                digit=temp%10
                rev=rev*10+digit
                temp=temp//10
            print()
            print("Reversed Number is ",rev)
    case 2:
            rev=0
            power=len(str(temp))
            for i in range(power):
                digit=temp%10
                rev=rev*10+digit
                temp=temp//10       
            if rev==n:
                 print(n,"Is Pelindrome ")
            else:
                 print(n,"is not Pelindrome ")
    case 4:
          sum=0
          l=len(str(temp))
          for i in range(l):
               digit=temp%10
               sum+=1
               temp//=10
          print("The digits are ",sum)
    case 5:
          print("Invalid choice. Please try again.")
    case 6:
          if  choice>=5:
               print("Exiting program... Thank you!")

 """
#2
""" 2.
 Employee Salary Processor

Scenario:
You are developing an Employee Salary Processing System for a company’s HR department. The system is used to manage and calculate employee salary details such as allowances, tax deductions, and final payable salary.

The HR staff may not always follow the correct sequence while using the system. For example, they might try to calculate net salary or tax before entering the basic salary. Your program must handle such situations properly.

👉 Important Condition:
If the Basic Salary is not entered, the system should display:
"Please enter basic salary first"
and should not perform any further calculations.

The system should be menu-driven and must continue running until the user selects Exit. All operations should be handled using match-case.

Menu Options:
1 → Enter Basic Salary
2 → Calculate HRA (20%) and DA (10%)
3 → Calculate Net Salary
4 → Tax Deduction

* Salary > 50000 → 10% tax
* Otherwise → 5% tax
  5 → Display Salary Slip
  6 → Exit

---

Sample Run 1:
Input:
Enter your choice: 3

Output:
Please enter basic salary first

---

Sample Run 2:
Input:
Enter your choice: 1
Enter Basic Salary: 40000

Output:
Basic Salary recorded successfully

---

Sample Run 3:
Input:
Enter your choice: 2

Output:
HRA: 8000
DA: 4000

---

Sample Run 4:
Input:
Enter your choice: 3

Output:
Net Salary (before tax): 52000

---

Sample Run 5:
Input:
Enter your choice: 4

Output:
Tax Deduction: 5200

---

Sample Run 6:
Input:
Enter your choice: 5

Output:
----- Salary Slip -----
Basic Salary: 40000
HRA: 8000
DA: 4000
Net Salary: 52000
Tax: 5200
Final Salary: 46800

---

Sample Run 7 (Invalid Choice):
Input:
Enter your choice: 9

Output:
Invalid choice. Please try again.

---

Sample Run 8 (Exit):
Input:
Enter your choice: 6

Output:
Exiting program... Thank you!
 """
#solution 2 
salary=0
a1=0
a2=0
hra=0
da=0
tax=0
while True:
    print("1 → Enter Basic Salary : ")
    print("2 → Calculate HRA (20%) and DA (10%) : ")
    print("3 → Calculate Net Salary : ")
    print("4 → Tax Deduction : ")
    print("5 → Display Salary Slip")
    print(" 6 → Exit")
    choice=int(input("Enter the choice : "))
    match choice:
        case 1 :
            salary=int(input("Enter the Basic Salary = "))
            a1=salary
            print(" Basic Salary = ",salary)
            print("Basic Salary recorded successfully")
        case 2:
            if salary==0:
                print("Please enter basic salary first")
            else:
                hra=(20/100)*salary
                print("HRA =",hra)
                da=(10/100)*salary
                print("DA ",da)
        case 3:
            if salary==0:
                print("Please enter basic salary first")
            else:
                salary=salary+hra+da
                a2=salary
                print(" Salary = ",salary)
        case 4 :
            if salary==0:
                print("Please enter basic salary first")
            else:
                if salary>50000:
                    tax=(10/100)*salary
                    print("Tax Deduction = ",tax)
                  #  print("Final Salary = ",salary-tax)
                else:
                    tax=(5/100)*salary
                    print("Tax Deduction = ",tax)
                    #print("Final Salary = ",salary-tax)

        case 5 :
            if salary==0:
                print("Please enter basic salary first")
            else:
                print("....Salary Slip ......")
                print("Basic Salary = ",a1)
                print("HRA = ",hra)
                print("DA ",da)
                print("Net Salary =",a2)
                print("Tax Deduction = ",tax)
                print("Final Salary = ",salary-tax)
        case 6|7|8:
            print("Exiting program... Thank you!")     




#3
""" 3.

 Smart Banking System

Scenario:
You are developing a Smart Banking System for a bank to help customers perform basic banking operations such as deposit, withdrawal, balance checking, and interest calculation.

Sometimes, users may try to withdraw money or check balance before depositing any amount. Your system must handle such situations properly.

👉 Important Condition:
If no amount has been deposited yet, the system should display:
"No balance available. Please deposit first"
and should not allow withdrawal, balance check, or interest calculation.

The system should be menu-driven and must continue running until the user selects Exit. All operations should be handled using match-case.

Menu Options:
1 → Deposit Money
2 → Withdraw Money
3 → Check Balance
4 → Apply Interest

* Balance > 50000 → 5% interest
* Otherwise → 3% interest
  5 → Exit

---

Sample Run 1:
Input:
Enter your choice: 2

Output:
No balance available. Please deposit first

---

Sample Run 2:
Input:
Enter your choice: 1
Enter amount to deposit: 10000

Output:
Amount deposited successfully

---

Sample Run 3:
Input:
Enter your choice: 3

Output:
Current Balance: 10000

---

Sample Run 4:
Input:
Enter your choice: 2
Enter amount to withdraw: 15000

Output:
Insufficient balance

---

Sample Run 5:
Input:
Enter your choice: 4

Output:
Interest added: 300
Updated Balance: 10300

---

Sample Run 6:
Input:
Enter your choice: 2
Enter amount to withdraw: 5000

Output:
Withdrawal successful

---

Sample Run 7 (Invalid Choice):
Input:
Enter your choice: 9

Output:
Invalid choice. Please try again.

---

Sample Run 8 (Exit):
Input:
Enter your choice: 5

Output:
Exiting system... Thank you!

--- """
#solution 3
""" balance =0
while True:
    print("..........Menu..........")
    print("1 → Deposit Money")
    print("2 → Withdraw Money")
    print("3 → Check Balance")
    print("4 → Apply Interest")
    choice=int(input("ENter the choice : "))
   # balance =0
    match choice:
        case 1 :
            
                depo=int(input("Enter the Amount to Deposite "))
                balance=balance+depo
                print("Amount Deposite Successfully")
                print("Balance = ",balance)
        case 2:
                print(balance)
                if balance==0:
                     print("No balance available. Please deposit first")
                else:
                    wi=int(input("Enter the Amount to withdraw :"))
                    if balance<wi:
                        print("Insfficiant balance .....")
                    else:
                        balance=balance-wi
                        print()
                        print("Balance = ",balance)
                        print("Amount Withdram Successfuully")
        case 3:
                if balance==0:
                    print("No balance available. Please deposit first")
                else:
                     print()
                     print("Your Account balance is ",balance)
        case 4:
              if balance==0:
                    print("No balance available. Please deposit first")
              else:
                if balance>5000:
                        per=(5/100)*balance
                        print("Interest Added ",per)
                        print("Balance ",balance+per)
                else:
                        per2=(3/100)*balance
                        print("Interest Added ",per2)
                        print("Balance ",balance+per2)
        case 5|6|7|8:
                print("Invalid Choice ") """

#4
""" 
4. Electricity Bill Management System

You are developing an Electricity Bill Management System for a power distribution company. The system helps calculate electricity bills for customers based on their unit consumption.

Sometimes, the operator may try to calculate the bill or apply surcharge before entering the number of units consumed. Your system must handle such situations properly.

👉 Important Condition:
If units are not entered, the system should display:
"Please enter units consumed first"
and should not perform further calculations.

The system should be menu-driven and must continue running until the user selects Exit. All operations should be handled using match-case.

Menu Options:
1 → Enter Units Consumed
2 → Calculate Bill Amount

* First 100 units → ₹5 per unit
* Next 100 units → ₹7 per unit
* Above 200 units → ₹10 per unit
  3 → Apply Surcharge
* If bill > 2000 → 10% surcharge
* Otherwise → 5% surcharge
  4 → Display Final Bill
  5 → Exit

---

Sample Run 1:
Input:
Enter your choice: 2

Output:
Please enter units consumed first

---

Sample Run 2:
Input:
Enter your choice: 1
Enter units consumed: 250

Output:
Units recorded successfully

---

Sample Run 3:
Input:
Enter your choice: 2

Output:
Bill Amount: 1700

(Explanation: 100×5 = 500, 100×7 = 700, 50×10 = 500 → Total = 1700)

---

Sample Run 4:
Input:
Enter your choice: 3

Output:
Surcharge: 85

---

Sample Run 5:
Input:
Enter your choice: 4

Output:
----- Final Bill -----
Units: 250
Bill Amount: 1700
Surcharge: 85
Total Payable: 1785

---

Sample Run 6 (Invalid Choice):
Input:
Enter your choice: 9

Output:
Invalid choice. Please try again.

---

Sample Run 7 (Exit):
Input:
Enter your choice: 5

Output:
Exiting system... Thank you!

--- """
#solution 4
""" bill=0
units=0
while True:
    print("1 → Enter Units Consumed : ")
    print("2 → Calculate Bill Amount : ")
    print("3 → Apply Surcharge : ")
    print(" 4 → Display Final Bill : ")
    print("5 -> Exit : ")
    choice =int(input("Enter the Choice : "))
    match choice:
        case 1:
            print()
            units=int(input("Enteer the Units : "))
        case 2:
            if units==0:
                print("Please enter units consumed first")
            else:
               bill=units*5 if units<=100 else (units-100)*7+100*5 if 101<units<300 else (units-300)*10+100*5+200*7 if units>300 else""
               print("Bill Amount = ",bill)
        case 3:
            if units==0:
                print("Please enter units consumed first")
            else:
                if bill>2000:
                    sur1=(10/100)*bill
                    print("Surcharge =",sur1)
                else:
                    sur1=(5/100)*bill
                    print("Surcharge = ",sur1)
        case 4:
            if units==0:
                print("Please enter units consumed first")
            else:
                print()
                print("Final Bill =",bill+sur1)
        case 5 :
            print()
            print("Exiting system... Thank you!")
                 """