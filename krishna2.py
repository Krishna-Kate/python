# finding a leap year between 1900 to 2001 using for loop 
for i in range(1900,2001):
    if (i%4==0):
        print("leap year between 1900 to 2001 is =",i,end=' ')
else:
    print("terminated")

# finding a leap year between 1900 to 2001 using while loop
i=1900
while(i<=2001):
    if (i%4==0 and i%400==0):
        print(i,end=' ') 