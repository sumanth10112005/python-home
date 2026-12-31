unit= float(input("enter the amount of units :"))
if(unit<=0):
    print("enter the correct amount")    
elif(unit <=100):
    print("the total amount is :",unit*1.5)
elif(unit <=200):
    print("the total amount is :",100*1.5+(unit-100)*3)
elif(unit <=300):
    print("the total amount is :",100*1.5+100*3+(unit-200)*5)
elif(unit>300):
    print("the total amount is :",100*1.5+100*3+100*5+(unit-300)*7.0)