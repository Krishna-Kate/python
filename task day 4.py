# 1.Square and Cube using ** operator

num = int(input("Enter a number: "))
square = num **2
cube = num ** 3
print("Square:", square)
print("Cube:", cube)




#2. Compare two numbers using comparison operators

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)



#3.Check if the entered number is equal to 100

num = int(input("Enter a number: "))

if num == 100:
    print("The number is exactly 100!")
else:
    print("The number is not 100.")


 
 #4.Check if number is between 10 and 50 using and operator

num = int(input("Enter a number: "))

if num > 10 and num < 50:
    print("Number is between 10 and 50.")
else:
    print("Number is not between 10 and 50.")

#5. Assignment operator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("a += b:", a + b)
print("a -= b:", a - b)
print("a *= b:", a * b)
print("a /= b:", a / b)
print("a %= b:", a % b)
print("a //= b:", a // b)
