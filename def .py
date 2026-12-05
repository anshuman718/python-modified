def goodnight(name,batmantime):
    print("Good night," + name) # This function takes two parameters, name and batmantime. It prints a good night message along with the name and then prints the batmantime. Finally, it returns the string "sleep".
    print(batmantime)
    return "sleep"
    
    
goodnight(" Henry","be ready for bat.")  # This is a function call which calls the goodnight function and passes the arguments " Henry" and "be ready for bat." to it. It will print the good night message along with the name and then print the batmantime. Finally, it will return the string "sleep".
a = goodnight("Harry","be ready for magic")# This is a function call which calls the goodnight function and passes the arguments "Harry" and "be ready for magic" to it. It will print the good night message along with the name and then print the batmantime. Finally, it will return the string "sleep" and assign it to the variable a.
print(a)


def goodevening(ending,name=" Henry"): # This function takes two parameters, ending and name. The name parameter has a default value of " Henry". If the function is called without passing a value for the name parameter, it will use the default value. The function prints a good evening message along with the name and then prints the ending.
    print(f"Good evening {name}") # This line prints a good evening message along with the name. The name is formatted using an f-string which allows us to include the value of the name variable in the string.
    print(ending)

goodevening("IT'S TIME!","George") # This is a function call which calls the goodevening function and passes the arguments "IT'S TIME!" and "George" to it. It will print the good evening message along with the name "George" and then print "IT'S TIME!".



def goodevening(ending,name=" Henry"):
    print(f"Good evening {name}")
    print(ending)

goodevening("IT'S TIME!")