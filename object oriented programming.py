class assistant:
    
    language="English,spanish" # class attribute
    salary="1 milion $"
    def getInfo(self): 
        print(f"The language is {self.language}.") 

    @staticmethod
    def greet():
        print("Good afternoon!")



alfred=assistant()
alfred.name="Alfred pennyworth" # instance attribute
alfred.greet()
alfred.getInfo()
assistant.getInfo(alfred)

print(alfred.name,alfred.salary)

Robin=assistant()
print(Robin.salary)

# Here name is object attribute and rest are class attributes.



print("END of 1:")

class Batman_year_1():
    story="Batman origin and starting year"
    Villian="Falcon,"

    def __init__(self,ending): # dunder method is automatically called 
        self.ending=ending  
        print(f"Some information from the comic:{self.story},{self.Villian}") 


Batman = Batman_year_1("  Batman knows that a new chaotic criminal named Joker is causing some trouble.") # this is the ending
print(Batman.Villian,Batman.ending)
        
 

 