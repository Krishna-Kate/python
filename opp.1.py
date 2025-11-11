from http.client import SWITCHING_PROTOCOLS


class car:
    #variable / DATA MEMBER
    x=10
    print(x)

    # function for display
    def display(self):
        print("I am in class")

# #object creation / instance of car class
obj1=car()       
obj1.x
obj1.display()


#create a class c
class libaray:
    #variable
    book_name="cheminstry"
    print(book_name)

    #FUNCTION FOR DISPLAY
    def display(self):
        print("I am reading cheminstr book")


        class school:
            #constructer,magic method ,dardares method
            def __init__(self,School_name,year):
                self ,School_name = School_name
                self.year= year

        
            def show(self):
                print("my School name is",self.School_name)
                print("my scgoll eastablishment year is :",self.year)

s1= SWITCHING_PROTOCOLS("Mssu",1999) 
s1.School_name+"Mssu"
s1.year=2000
s1.show()

          

