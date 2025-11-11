# Input a few numbers from user and do various mathematical operations like sum, 
# average, find min and maximum

Num1=int(input("Enter the Number 1 from User:"))
Num2=int(input("Enter the Number 2 from User:"))
Num3=int(input("Enter the Number 3 from User:"))
Num4=int(input("Enter the Number 4 from User:"))

# Sum of Four Numbers
Sum = Num1 + Num2 + Num3 + Num4
print("Sum of the Numbers:",Sum)

# Average 
Avg = Sum / 4
print("Average of Numbers is:",Avg)

# Max value of 4 Numbers
if Num1 > Num2 and Num1 > Num3 and Num1 > Num4:
    print("Num1 is Maximum",Num1)
elif Num2 > Num3 and Num2 > Num4:
    print("Num2 is Maximum",Num2)
elif Num3 > Num4:
    print("Num3 is Maximum",Num3)
else:
    print("Num4 is Maximum",Num4)


# Min value of 4 Numbers
if Num1 < Num2 and Num1 < Num3 and Num1 < Num4:
    print("Num1 is Min",Num1)
elif Num2 < Num3 and Num2 < Num4:
    print("Num2 is Min",Num2)
elif Num3 < Num4:
    print("Num3 is Min",Num3)
else:
    print("Num4 is Min",Num4)
