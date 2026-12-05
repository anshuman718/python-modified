class Franchise:
    name = "star wars"
    def printname(self):
        print(f"The name of the franchise  is {self.name}")


class Parent:
    company = "Disney"
    def printcompany(self):
        print(f"The company is {self.company}")


class Film(Franchise,Parent):
    main_villian = "Darth Vader"
    def printmain_villian(self):
        print(f"The main villian is {self.main_villian}")


z = Film()# This class has all methods of the parent class.
z.printname()
z.printcompany()
z.printmain_villian()
