Weight = float(input("Enter your weight in KG : "))
Height = float(input("Enter your height in meters : "))
bmi = Weight / (Height*Height)
print("Your BMI is : ",round(bmi,3))