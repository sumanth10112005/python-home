cgpa = float(input("Enter the cgpa: "))
if (cgpa<=0 or cgpa>10):
    print("enter the right cgpa")
elif(cgpa>0 and cgpa<=10):
    print("the percentage is",(cgpa-0.5 )*10)
