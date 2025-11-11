# Calculate values of equations or arithmetic expression 
# like commission, interest, 
# compound interest and so on. 

# Equations 
# 1. Area of cricle = PI*r*r
radius =int(input("Enter the radius of Circle:"))
PI = 3.14
Area_of_circle = PI  *  radius * radius
print("Area of circle is:",Area_of_circle) 


# 2. commission 
Sales = float(input("Enter the Sales amount:"))
rate = int(input("Enter the rate for Sales:"))

Commission = Sales * rate / 100
print("Commission is",Commission,"Rs")

# 3. Simple Intereset

Principal = float(input("Enter the Principal:")) 
Rate = float(input("Enter the Rate:"))
Time = float(input("Enter the Time in yrs:"))

Simple_Interset = (Principal * Rate * Time )/ 100

print("Simple Interset is:",Simple_Interset)

# 4. Compound Intereset 

Compound_Intereset = Principal * ((1+Rate/100) ** Time) - Principal
print("Compound Intereset is:",Compound_Intereset)