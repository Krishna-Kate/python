# IMP program of finding sum of 1+1/2+....+1/n
#n=int(input("enter a number:"))
#s=0.0
#for i in range(1,n+1):
 #   a=1.0/i
  #  s=s+a
#print("sum of 1+1/2+....+1/"+str(n)+"is"+str(s))  


for i in range(1,7):
    ch='A'
    print()
    for j in range(1,i+1):
        print(ch,end='\t')
        ch=chr(ord(ch)+1)


        