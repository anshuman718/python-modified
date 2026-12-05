# A class is like an empty form and object is a filled form .Multiple objects can be created from a single class.


class batman():
    symbol="bat"
    height="6 feet 4 inches /" # symbol and height are class attributes.

bruce = batman()
bruce.fullname="Bruce wayne" # Here fullname is object attribute and rest are class attributes as they directly belong to the class.
print(bruce.height,bruce.symbol,bruce.fullname) 

class Myclass:
    c = 4
p2 = Myclass()
print(p2.c)

class BATMAN:
    def __init__(self,name,power): # These methods which start with underscore are known as dunder methods.
        self.name = name # Dunder method is automatically called.
        self.power = power 
         # __init__() is also known as a constructor.
p1 = BATMAN("Captain america",99) 
print(p1.name , p1.power)



class legend:
    name="Batman"
    theme="bat"
    networth="$10000"
    
    
    
    def info(self):
        print(f"{self.name} is a {self.theme}") # This is a method which prints the name and theme of the legend. The self parameter is used to access the attributes of the class within the method. It refers to the instance of the class that is calling the method.


a = legend()
b = legend()
c=legend()
a.name="Bruce wayne"
a.theme="Buisnessman"
b.name= "Tony stark"
b.theme="Buisnessman"
print(a.name,a.theme)


a.info()
b.info()
c.info()




class vampire:
    def __init__(self,theme,height):
        self.theme = theme
        self.height= height


p5= vampire("blood",199)
print(p5.theme)
print(p5.height)



class Jacqueline():
    character = "Joker"
    Enemy="Batman"
    Films="The dark knight"
    def get_info(self):
        print(f"The film is {self.Films} and his enemy is {self.Enemy}")
wayne=Jacqueline()
wayne.get_info() 
Jacqueline.get_info(wayne)


class Jacqueline():
    character = "Joker"
    Enemy="Batman"
    Films="The dark knight"
    @staticmethod # This function doesn't need any object.
    def get_info():
        print(f"The film is The dark knight and his enemy is Batman. ")
    
wayne=Jacqueline()
wayne.get_info() 
