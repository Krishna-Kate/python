class student:

    #fuuction without parameter
    def IT_student(self):
        print("have programming skills")

    def cs_student(self):
        print("also have programming skills")

    def civil_stuident(self):
        print("have career in constructive sites")

    def electrical_student(self):
        print("career in electrical field") 

    def mechanical_student(self):
        print("have more information about automotive ") 

    def info(self,s_name,Age):
        self.s_name="kunal"
        self.Age=23
        print(self.Age,self.s_name)

    def mark(self,s_name,marks):
        self.s_name="priyanshu"
        self.marks="79"
        print(self.s_name,self.marks)
        

#object ceation

s1=student()
s1.civil_stuident()
s1.cs_student()
s1.electrical_student()
s1.mechanical_student()
s1.IT_student()
s1.info("name","age")
s1.mark("name","marks")

class rbi:

    def holder(self,full_name,address):
        self.full_name=full_name
        self.address=address
        print("account holder name:",self.full_name)
        print("account holder address:",self.address)

    def account_N(self,ac_no):
        self.ac_no=int(input("enter a account number:"))
        if self.ac_no != 20203456789:
           print("account no does not match")
        else:
            print(self.ac_no)

R1=rbi()
R1.account_N(20203456789)


        

    