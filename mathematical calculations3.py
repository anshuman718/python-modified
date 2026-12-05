
f = 1

while(f<499955454455):
    print(f)
    if f == 3459:
       break

    
    
    f +=1
 
 
def sum():

 a = (input("Enter your number:")) # Here we have written a program to take three numbers as input 


 b = (input("Enter your number:"))

 c = (input("Enter your number:"))


 sum= ( a+ b+c)# The result will be the sum of the three numbers .

 print(sum)# But the result shown here will be 555 if a ,b,c are all 5.This happens because the value entered by the user in input is in the form of string.we can change this by writing int outside the bracket to make it an integer.
sum()




def percentage():

 a = int(input("Enter your marks:"))


 b = int(input("Enter your marks:"))

 c = int(input("Enter your marks:"))


 percentage= ( a+ b+c)/300*100

 print(percentage)
percentage()

# We have made a function to calculate percentage.

g = 3
while g < 55:
   print(g)
   g+=1

else:
   print("g is no longer smaller than 55.")



