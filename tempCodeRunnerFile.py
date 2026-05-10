clS=int(input("Enter number of classes: "))
students=int(input("Enter students per class:"))
subjects=int(input("Enter subjects per student:"))

for c in range(1,clS+1):
    print("CLASS ",c)
    for stu in range(1,students+1):
        print("Student ",stu)
        total = 0
        for mar in range(1,subjects+1):
            x=(int(input("Enter the Marks "))) 
            total+=x
        print("Student",stu,"Marks ",total)