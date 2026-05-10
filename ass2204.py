""" 1. Smart Credit Card Approval System

A bank evaluates credit card applications based on income, credit score, employment type, and existing debt.

If income is greater than or equal to 50000, then check credit score. If credit score is greater than or equal to 750, then check debt. If debt is less than 20000, approve Premium Card; otherwise approve Gold Card. If credit score is less than 750, then check employment type. If employment is government and credit score is at least 650, approve Gold Card; otherwise reject.

If income is less than 50000, then check if income is at least 30000 and credit score is at least 700. If yes, approve Silver Card; otherwise reject.

Input:
Income = 45000
Credit Score = 720
Employment = private
Debt = 10000
Output:
Card Type = Silver Card """
#solution
""" i=int(input('Income = '))
cs=int(input('Credit Score = '))
e=input("Employmnet = ").lower()
d=int(input("Debt = "))
if i>=5000:
    if cs>=750:
        if d<20000:
            print("Card Type = premium card")
        else:
            print('Card Type = Gold card')
    elif cs<750:
        if e=="government" and cs>=650:
            print('Card Type = gold cars')
        else:
            print("Card Type = rejected")
 """

#2
""" 2. Hospital Emergency Priority System

A hospital assigns treatment priority based on age, severity, and insurance.

If severity is critical, then check age. If age is 60 or above, assign Immediate ICU; otherwise assign Emergency Ward.

If severity is moderate, then check insurance. If insured, assign Priority Treatment; otherwise assign General Queue.

If severity is low, then check age. If age is less than 10, assign Pediatric Priority; otherwise assign Wait.

Input:
Age = 65
Severity = critical
Insurance = yes

Output:
Treatment = Immediate ICU """
#solution
""" age=int(input("Age = "))
s=input("SEverity = ").lower()
i=input("Insurance = ").lower()
if s=="critical":
    if age>=60:
        print("Treatment = Immediate ICU ")
    else:
        print("Treatment = Emergency Ward.")    
elif s=="moderate ":
    if i=="insured":
        print("Treatment = Priority Treatment;")
    else:
        print("Treatment = General Queue")
elif s=="low":
    if age<=10:
        print("Treatment =  Pediatric Priority")
    else:
        print("Treatment = wait ")   """  
        
#3
""" 3. Smart Scholarship Allocation System

A scholarship is provided based on marks, family income, and category.

If marks are 85 or above, then check income. If income is less than or equal to 300000, then check category. If category is not general, give Full Scholarship; otherwise give 75% Scholarship. If income is above 300000, give 50% Scholarship.

If marks are between 70 and 84, then check income. If income is less than or equal to 200000, give 50% Scholarship; otherwise give 25% Scholarship.

If marks are below 70, no scholarship is given.

Input:
Marks = 88
Income = 250000
Category = OBC
 
Output:
Scholarship = Full Scholarship """
#solution
""" marks=int(input("Marks = "))
inc=int(input("Income = "))
cat=input("Category = ").lower()
if marks>=85:
    if inc<=300000:
        if cat!="general":
            print("Scholarship = Full Scholarship ")
        else:
            print("Scholarship = 75% Scholarship ")
    elif inc<300000:
        print("Scholarship = 50% Scholarship ")
elif 70<marks<84:
    if inc<=200000:
        print("Scholarship = 50% Scholarship ")
    else:
        print("Scholarship = 25% Scholarship ")                    
else:
    print("schlorship = no schlorship ") """
#4
""" 4. Airline Ticket Pricing Engine

An airline calculates ticket price based on class, distance, and booking time.

If class is business, then check distance. If distance is greater than 1000, price is 8000; otherwise 5000.

If class is economy, then check distance. If distance is greater than 1000, then check booking time. If booking is early, price is 4000; otherwise 5000. If distance is less than or equal to 1000, price is 2500.

Input:
Class = economy
Distance = 1200
Booking = early

Output:
Ticket Price = 4000 """
#solution
""" c=input("Class = ").lower()
d=int(input("Distance = "))
b=input("Booking = ").lower()
if c=="business":
    if d>1000:
        print("Ticket Price = 8000")
elif c=="economy":
    if d>1000:
        if b=="early":
            print("Ticket Price = 4000")
        else:
            print("Ticket Price = 5000")    
    else:
        print("Ticket Price = 2500")        
 """
#5
""" 5. Smart Exam Evaluation System

A student’s result depends on marks, attendance, and internal score.

If marks are 40 or above, then check attendance. If attendance is 75 or above, then check internal marks. If internal is 20 or above, result is Pass; otherwise Grace Pass. If attendance is below 75, result is Detained.

If marks are below 40, then check if marks are at least 35 and internal is at least 25. If yes, result is Reappear; otherwise Fail.

Input:
Marks = 38
Attendance = 80
Internal = 26

Output:
Result = Reappear """
#solution
""" m=int(input("Marks = "))
a=int(input("Attendance = "))
i=int(input("Internal = "))
if m>=40:
    if a>=75:
        if i>=20:
            print("Result = pass")
        else:
            print("Result =  Grace pass") 
    elif a<75:
             print("Result = Deatined ")
elif m<=40:
    if m>=35:
        if i>=25:
            print("Result = Reappear")
        else:
            print("Result = Fail") """                                   

#6
""" 6. Banking Fraud Detection System

A bank checks fraud risk based on transaction amount, location, device, and transaction count.

If amount is greater than or equal to 50000, then check location. If location is international, then check device. If device is new, then check transaction count. If transactions are more than 3, mark High Risk (Block); otherwise Medium Risk. If device is not new, mark Medium Risk.

If location is domestic, then check transaction count. If more than 5, mark Medium Risk; otherwise Low Risk.

If amount is less than 50000, then check unusual activity. If yes, then check device. If device is new, mark Medium Risk; otherwise Low Risk. If no unusual activity, mark Safe.

Input:
Amount = 70000
Location = international
Device = new
Transactions = 4

Output:
Risk Level = High Risk (Blocked) """
#solution 
""" a=int(input("Amount = "))
loc=input("Location = ").lower()
dev=input("Device = ").lower()
tra=int(input("Transacction = "))
if a>=50000:
    if loc=="international":
        if dev=='new':
            if tra>=3:
                print('Risk Level = High Risk(Blocked)')
            else:
                print("Risk Level = Medium  Risk")    
        else:
            print("Risk Level = Medium  Risk")
    elif loc=="domestic":
            if tra>=5:
                print("Risk Level = Medium  Risk")
            else:
                print("Risk Level = Low  Risk")
else:
    if dev=="new":
        print("Risk Level = Medium  Risk")
    else:
        print("Risk Level = Low Risk") """
                 
#7
""" 7. University Result Classification System

A university assigns final class based on marks, backlog, and project score.

If marks are 75 or above, then check backlog. If backlog is 0, then check project score. If project score is 80 or above, assign First Class with Distinction; otherwise First Class. If backlog is not 0, assign First Class.

If marks are between 60 and 74, then check backlog. If backlog is less than or equal to 2, assign Second Class; otherwise Pass Class.

If marks are between 50 and 59, assign Pass. Otherwise Fail.

Input:
Marks = 78
Backlogs = 0
Project = 85

Output:
Result = First Class with Distinction """
#solution
""" m=int(input('Marks = '))
b=int(input("Backlogs = "))
p=int(input("Project = "))
if m>=75:
    if b==0:
        if p>=80:
            print("Result = First Class with Distinction")
        else:
            print("Result = First Class ")    
    else:
        print("Result = First Class ")
elif 60<=m<74:
    if b<=2:
        print("Result = Second  Class ")        
    else:
        print("Result = pass Class ")
elif 50<m<59:
    print("Result = pass Class ")
else:
    print("Result = Fail ")
 """
#8
""" 8. E-Commerce Dynamic Pricing System

An e-commerce system gives discount based on demand, stock, user type, and festival.

If demand is 80 or above, then check stock. If stock is less than 50, then check user type. If user is premium, then check festival. If festival is yes, give 20% discount; otherwise 10%. If user is not premium, no discount. If stock is 50 or more, give 5% discount.

If demand is between 40 and 79, then check festival. If yes, give 10% discount; otherwise no discount.

If demand is below 40, then check stock. If stock is greater than 200, give 15% discount; otherwise no discount.

Input:
Demand = 85
Stock = 40
User Type = premium
Festival = yes

Output:
Discount = 20% """
#solution
""" d=int(input("Demand = "))
s=int(input("Stock = "))
ut=input("User type = ")
fes=input("Festival = ")
if d>=80:
    if s<50:
        if ut=="premium":
            if fes=="yes":
                print("Discount = 20% ")
            else:
                print("Discount = 10% ")
    else:
        print("Discount = 5% ")
elif 40<d<79:
    if fes=="yes":
        print("Discount = 10% ")
    else:
        print("Discount = No Discount ")

else:
    if s>200:
        print("Discount = 15% ")
    else:
        print("Discount = No Discount ") """

#9
""" 9. Smart Loan Eligibility System

A bank approves loans based on salary, age, credit score, and EMI.

If salary is 40000 or above, then check age. If age is between 21 and 60, then check credit score. If credit score is 750 or above, then check EMI. If EMI is less than or equal to 40% of salary, approve at 8%; otherwise approve at 10%. If credit score is below 750, then check if it is at least 650. If yes, approve at 12%; otherwise reject.

If salary is below 40000, then check if salary is at least 25000 and credit score is at least 700. If yes, approve at 13%; otherwise reject.

Input:
Salary = 50000
Age = 30
Credit Score = 760
EMI = 18000

Output:
Loan Status = Approved at 8% """
#solution
""" s=int(input("Salary = "))
age=int(input("Age  = "))
cs=int(input("Credit Score = "))
emi=int(input("EMI   = "))
if s>=40000:
    if 21<age<60:
        if cs>=750:
            if emi<=(40/100)*s:
                print("Loan Status = Approved at 8% ")
            else:
                print("Loan Status = Approved at 10% ")
        elif cs>=650:
            print("Loan Status = Approved at 12% ")            
        else:
            print("Loan Status =  Not Approved ")
elif s<40000:
    if s>=25000:
        if cs>=700:
            print("Loan Status = Approved at 13% ")
        else:
            print("Loan Status =  Not Approved ") """

#10
""" 10. Military Recruitment Fitness System

Selection is based on age, BMI, running time, and medical condition.

If age is between 18 and 25, then check BMI. If BMI is between 18 and 25, then check running time. If running time is less than or equal to 15 minutes, then check medical. If medical is fit, select; otherwise medical reject. If running time is more than 15, physical fail. If BMI is not in range, BMI fail.

If age is between 26 and 30, then check running time and medical. If running time is less than or equal to 14 and medical is fit, conditional selection; otherwise reject.

If age is above 30 or below 18, not eligible.

Input:
Age = 23
BMI = 22
Running Time = 14
Medical = fit

Output:
Selection Status = Selected """
#solution
age=int(input("Age  = "))
bmi=int(input("BMI = "))
rt=int(input("Running Time = "))
med=input("Medical = ").lower()
if 18<age<25:
    if 18<bmi<25:
        if rt<=15:
            if med=="fit":
                print("Selection Status = Selected ")
            else:
                print("Selection Status = Rejected ")    
        else:
            print("Selection Status = Physical Fial  ")        
    else:
        print("Selection Status = BMI rejected ")         
elif 26<age<30:
    if rt<=14:
        print("Selection Status = Medical is fit ,conditional selection")
    else:
        print("Selection Status = Rejected ")            