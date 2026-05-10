#1
""" 1. Smart Voting & ID Verification System
   A government system verifies whether a citizen can vote and whether they have a valid ID.

* If age ≥ 18 → Eligible to vote
* If ID proof is available → Allowed inside booth

Input:
Enter age: 22
Do you have ID (yes/no): yes

Output:
Eligible to vote
Allowed inside booth
 """
#solution
""" age=int(input("Enter age = "))
if age>=18:
    print("Eligibile to vote ")
else:
    print("Your are under age ")

id=input("Do you have id (yes/no )")
 
if id=="yes":
    print("Allowed inside booth")
else:
    print("Not Allowed inside the booth")  """   

#2
""" 2. Student Performance Analyzer
   A school wants to evaluate students based on marks.

* If marks ≥ 40 → Pass
* If marks ≥ 75 → Distinction

Input:
Enter marks: 80

Output:
Pass
Distinction """
#solution
""" marks=int(input("Enter marks: "))
if marks>=75:
    print("Distinction")
elif marks>=40:
    print("Pass")
else:
    print("Fail ") """


#3
""" 3. E-Commerce Offer Engine
   An online store provides multiple offers independently:

* If cart value ≥ 500 → Free delivery
* If cart value ≥ 1000 → 10% discount coupon

Input:
Enter cart value: 1200

Output:
Free delivery applied
Discount coupon unlocked """
#solution
""" value=int(input("Enter the  value :  "))
if value>=500 and value<1000:
    print("Free Delivery ")
if value>=1000:
    print("10% Discount coupon ")
   
else:
    print("Thank you") """

#4
""" 4. Gym Membership Eligibility Checker
   A gym checks multiple conditions:

* If age ≥ 18 → Allowed for gym
* If BMI > 25 → Suggest weight loss program

Input:
Enter age: 25
Enter BMI: 27

Output:
Gym access granted
Enroll in weight loss program """
#solution
""" age=int(input("Enter age = "))
bmi=int(input("enter BMI = "))
if age>=18:
    print("Gym access granted ")
else:
    print("Gym access is not allowed")
if bmi>=27:
    print("Enroll in weight loss program")
else:
    print("Allow")  """       

#5
""" 5. Banking Security System
   A bank validates login attempt:

* If username is "admin" → Valid user
* If password length ≥ 8 → Strong password

Input:
Enter username: admin
Enter password: secure123

Output:
Valid user
Strong password """
#solution
""" name=input("Enter username : ")
admin="Dhruva"
if admin==name:
    print("Valid user")
else:
    print("incorrect username :") 

p=input("Enter the password : ")     
if len(p)>=8:
    print("Strong password ")
else:
    print("Enter a strong password ")   """
     
#6
""" 6. Weather Monitoring System
   A system checks weather conditions:

* If temperature ≥ 30 → Hot day
* If humidity ≥ 70 → High humidity alert

Input:
Enter temperature: 32
Enter humidity: 75

Output:
Hot day
High humidity alert """
#solution
""" 7. Salary Benefits System
   A company provides benefits:

* If salary ≥ 30000 → Eligible for PF
* If salary ≥ 50000 → Eligible for bonus

Input:
Enter salary: 55000

Output:
PF applicable
Bonus applicable """
#solution
""" salary=int(input("Enter the Salary "))
if salary>=30000 and salary<50000:
    print("Eligible for pf ")
if salary>=50000:
    print("Eligible for bonus ") """

#8
""" 8. Number Property Checker
   A system evaluates number properties:

* If number % 2 == 0 → Even number
* If number % 5 == 0 → Divisible by 5

Input:
Enter number: 20

Output:
Even number
Divisible by 5 """
#solution 
""" num=int(input("Enter the no. "))
if num%2==0:
    print("Even number ")
if num%5==0:
    print("Divisible by 5 ")
else:
    print("Don't Known") """
#9
""" 9. Library Access System
   A library checks:

* If membership is active → Entry allowed
* If books issued < 3 → Can issue more books

Input:
Membership active (yes/no): yes
Books issued: 2

Output:
Entry allowed
Can issue more books
 """
#solution
""" mem=input("Membership aactive (yes / no ): ")
if mem=="yes":
    print("Entry Allowed ")
if mem=="no":
    print("Not Allowed")

book=int(input("Books issue :"))
if book<=3:
    print("Can issue more books ")
else:
    print("Access is full")
 """
#10

""" 10. Online Exam System
    System evaluates exam conditions:

* If marks ≥ 40 → Pass
* If attendance ≥ 75 → Eligible for certificate

Input:
Enter marks: 60
Enter attendance: 80

Output:
Pass
Eligible for certificate """
#solution
marks=int(input("Enter marks = "))
if marks>=40:
    print("Pass")
else:
    print("Fail")
atte=int(input("Enter the attendence % "))
if atte>=75:
    print("Eligible for certificate ")
else:
    print("not Eligible")
    