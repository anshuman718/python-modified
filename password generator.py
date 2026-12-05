
import random
def secure():
    chars = "qwertyuiopasdfghjklzxcvbnm09876544213"
    length=int(input("Enter length :"))

    password = ""
    for a in range(length): # password will be of length letters.
       password+=random.choice(chars)
       print(a) # It will print form 0 to 3 if we enter the value of length as 4.
    print(password)
secure()
secure() 
secure()# This function will run three times.

def my_function(*hero):
    print("The greatest character is "+ hero[2]) # hero 2 means hero at position 2 starting from 0 which is batman.
my_function("superman","Hulk","Batman")



def my_function2(character1 ,character2,character3):
    print("The greatest character is " + character3) # It will print character 3
    # Another method to print the same using f string:
    print(f"Greatest character is: {character3}")
    print(character2) # output is hulk
    print(character1)# output is superman
my_function2(character1="superman",character2="Hulk", character3="Batman") 













         