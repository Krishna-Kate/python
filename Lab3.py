# Accept students marks for a few subjects and print 
# their results with grades. 
# Use various loops, conditional statements etc. 
n=int(input("Enter Number of Students:"))
Subjects=int(input("Enter Number of Subjects:"))

for i in range(n):
    marks = [] # Empty List
    for j in range(Subjects):
        m = float(input(f"Enter marks for Subjects:{i+1}:"))
        marks.append(m) # insert marls list 
    total = sum(marks)
    average = total / Subjects
    
    if average >=90:
        grade='A'
    elif average >=75:  
        grade='B'
    elif average >=50:
        grade='C'

    print("Total marks= ",total,"Average is=",average,"My Grade is",grade)
    

# i=5
# while(i <= 10):
#     print(i,end=" ")
#     i+=1 # i=i+1


# for i in range(5,11):
#     print(i,end=' ')

# for i in range(10):
#     if i == 5:
#         print(i+1)
# else:
#     print("Terminated!")

# for i in range(1,11):
#     if i >=1:
#         print("Loop started from 1")
#     elif i ==11:
#         print('Loop Terminated')
#     else:
#        print("if and elif not working!")

# control statments in python
# 1. break
# 2. continue
# 3. pass

