# Input a number and check for prime number, 
# Armstrong number, factorial, square, cube etc.
def is_prime(num):
    if num <=1:
        return False
    for i  in range(2,int(num**0.5)+1):
        if num % i==0:
            return False
    return True
print(is_prime(5))
#Amstrong Number in Python
num =int(input("Enter the number:"))
n=num
power=len(str(num))
total=0
while n < 0:
    digit=n % 10
    total+=digit**power # total = total + 
    n//=10
if total == num:
    print("Not an Amstrong number!")
else:
    print("Amstrong")

def fact(n):
    return 1 if n==0 or n==1 else n * fact(n-1)

num=5
print(fact(num))

def fact2():
    n =int(input("Enter the Number:"))
    fact =1
    for i in range(1,n+1):
        fact *= i
    print(fact)

fact2()

# cube
# sqaure