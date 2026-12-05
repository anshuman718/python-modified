class programmer:
    company = "Wayne Enterprises"
    def __init__(self,name,salary,pincode): # This method will be called automatically when we create an object and it is used to initialize the attributes of the class.
        self.name=name
        self.salary=salary
        self.pincode=pincode
d = 120000
John = programmer("John dalton",f"{d} $",456003) # name ,salary and pincode are the instance attributes because they are specific to the object and not shared by all objects of the class.
print(John.name,John.salary,John.pincode) # prints the name, salary and pincode of the object John.




class calculator():
    def __init__(self,number): 
        self.number=number

    def square(self):
        print(f"The square is {self.number*self.number}") # This is a method which calculates the square of the number and prints it.

    def squareroot(self):
        print(f"The square root is {self.number**0.5}") # This is a method which calculates the square root of the number and prints it. The square root is calculated by raising the number to the power of 0.5.


a = calculator(4) # Here we are creating an object of the class calculator and passing the number 4 as an argument to the constructor which initializes the number attribute of the object a with the value 4.
a.square()
a.squareroot()



class The_one_below_all():
    k = 8

a = The_one_below_all()
print(a.k) # prints the class attribute because instance attribute is not present.
a.k = 0 # Instance attribute
print(a.k) # prints the instance attribute




from random import randint # This is used to import the randint function from the random module which is used to generate a random integer between a given range.
class James_Bond_007():

    
    def physique(self,height,weight):
        print(f"The height of 007 is {height} and the weight is {weight}") # This is a method which takes height and weight as arguments and prints the physique of James Bond.
    
    def languages(self,languages,learning_time):
        print(f"The languages learned are {languages} and the time taken is {learning_time}") # This is a method which takes languages and learning time as arguments and prints the languages learned by James Bond and the time taken to learn those languages.

    def number(self):
        print(f"The number is {randint(1,9894)}") # This is a method which generates a random number between 1 and 9894 and prints it. The number is generated using the randint function from the random module which we imported at the beginning of the code.

bond = James_Bond_007()
bond.languages("swedish and spanish","4 months") # This is a method call which calls the languages method of the James_Bond_007 class and passes the arguments "swedish and spanish" and "4 months" to it. It will print the languages learned by James Bond and the time taken to learn those languages.
bond.number() # This is a method call which calls the number method of the James_Bond_007 class and it will print a random number between 1 and 9894.
bond.physique("6'3","278 pounds")  # This is a method call which calls the physique method of the James_Bond_007 class and passes the arguments "6'3" and "278 pounds" to it. It will print the height and weight of James Bond.


    
