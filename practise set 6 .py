# Program to find the greatest number:

g = int(input("enter the no:"))
g2 = int(input("enter the no:"))
g3 = int(input("enter the no:"))
g4 = int(input("enter the no:"))

if (g>g2 and g>g3 and g>g4):
    print("g is the greatest" ,g)

elif(g2>g and g2>g3 and g2>g4):
    print("g2 is the greatest",g2)

elif(g3>g and g3>g2 and g3>g4):
    print("g3 is the greatest" ,g3)

else:
    print("g4 is the greatest",g4)


# program to find if someone passed or failed:


h = int(input("enter marks 1:"))
h2 = int(input("enter marks 2:"))
h3 = int(input("enter marks 3:"))

total_percentage = (100*(h+h2+h3))/300

if(total_percentage>=33 and h>33 and h2>33 and h3>33): # If the total percentage is greater than 33 and marks in each subject is greater than 33 then the student is passed.
    print("you are passed")

else:
    print("you are failed")


    # Program to find if a message is a spam:



p1 = "Make a lot of money"
p2 = "suscribe this"
p3 = "click this"


message = input("enter your comment:")

if((p1 in message) or( p2 in message )or (p3 in message)):
    print("this is a spam")

else:
    print("this is not a spam")




# Program to find if name is full name or not:



user_name = input("enter the name:")

if(len(user_name)<10):
    print("this is not the full name")

else:
    print("this is the full name")



# Program to find if someone is a criminal or not

my_list = ["steven","Joseph","Harry","Henry"]

name  = input("enter your name:")

if(name in my_list):
    print("your name is in the criminal list")

else:
    print("you are clean!")


# Program to assign grade to someone:

number = int(input("enter your marks:"))

if(number<=100 and number>90):
    print("grade is ex.")
if(number<=90 and number>80):
    print("grade is a.")
if(number<= 80 and number>70):
    print("grade is b .")
if(number<=70 and number>60):
    print("grade is c.")
if(number<=60 and number>50):
    print("grade is d.")
if(number<=50 and number>40):
    print("grade is f.")


# Program to tell that about whom the post is:

post = "Hey harry bhai I am very good here how are you?"

if("harry" in post):
    print("this post is talking about harry bhai")
