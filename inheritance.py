class Film:
    planet = "Earth"
    def show(self):
        print(f"The name is {self.name}")



'''class cinema:
    planet = "Earth human civilization"
    def show(self):
        print(f"The name is {self.name}")

    def showorigin(self):
        print(f"The origin is {self.origin}")'''


class cinema(Film):
    planet = "Earth human civilization"
    


k = Film()
s = cinema()
print(k.planet,s.planet)
