Marks = float(input("Enter the marks from 0 to 100: "))
if Marks>100 or Marks<0:
    print("please enter the right marks")
elif(Marks>=90<100):
    print("The Grade is O")
elif(Marks>=80<90):
    print("the grade is A")
elif(Marks>=70<80):
    print("the grade is B")
elif(Marks>=60<70):
    print("the grade is C")
elif(Marks>=50<60):
    print("the grade is D")
elif(Marks>=40<50):
    print("the grade is E")
else:
    print("the student failed")
