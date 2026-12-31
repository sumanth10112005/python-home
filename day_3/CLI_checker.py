year = int(input("Enter the year if passing: "))
tenth = float(input("enter your 10th GPA: "))
twelve = float(input("enter your 12th Percentage: "))
cgpa = float(input("Enter your cgpa: "))
backlog = int(input("Number of current backlogs: "))
xp=input("Do you have python as a skill: Yes or No ",).lower().strip() 
if(cgpa<=0 or cgpa >10 or backlog<0 or year >2027 or xp != "yes" and xp != "no" or tenth>10 or tenth<=0 or twelve<=0 or twelve>100):
    print("Please enter the right value ")
elif(cgpa >=7.5 and backlog == 0 and xp == "yes" and tenth >=7.5 and twelve >=60 and year >=2026):
    print ("You are eligible for this job.")
else:
    print("you are not eligible for this job ")