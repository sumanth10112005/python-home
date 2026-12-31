Bill = float(input("Enter the amount of bill:"))
Tip = float(input("Enter the percentage of tip Eg :- 10,15,20 :"))
People = int(input("Enter the total number of people:"))
tip = Bill*(Tip/100)
Total_amount = Bill+tip
Per_Person = Total_amount/People
print ("Total bill is: " ,Total_amount)
print("Amount for each person is: " ,round(Per_Person,2))
