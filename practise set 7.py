# program for multiplication

n = int(input("enter a number:"))

for i in range(1,11):
    print(f"{n} X {i} = {n*i}")


# program for greeting person l as a starting letter

i = ["harry","henry","liam","chris","christopher","snyder"]

for name in i:
    if(name.startswith("l")):
        print(f"Hello {name}")



# program to solve problem 1 by while
n = 4
i = 1

while(i<11):
    print(f"{n} X {i} = {n*i}")


    i+=1


# program to find whether a number is prime or not


t = int(input("enter the number:"))
    
for i in range(2,t):
    if(t%i) ==0:
        print("Number is not prime")
        break

else:
    print("number is prime")


# program to sum numbers

n=int(input("enter the number:"))
i = 1
sum=0
while(i<=n):
    sum+=i
    i+=1

print(sum)



# star pattern 1:

"""
  *
 
 **

 
****
"""

k = int(input("Enter the number:")) 


for i in range(1,k+1): # There  will be n lines for 1,n+1.
  
  print(" "* (k-i),end="") # This is the program to print spaces / sub part 1
  print("*"*(2*i-1),end="")# This is the program to print stars/sub part 2

  print("")


# Explanation: for k = 3
# sub part 1 : In first line there will be two spaces because 1 space * 3-1 is 2 spaces ,i is 1 in first case and k will remain constant throught .In second line there are 1 space* 3-2 = 1 space , i becomes 3.In third line spaces are 1*3-3  = 0 spaces,i becomes 3.i will not further become 4 because (1,4) is 1 to 3 .If it was (1,5) then in next line i would become 4 and space is 1* 3-4 = -1 or 0 spaces.


# sub part 2: In first line i is 1 then stars = * X (2 X i -1) or * X 1 or 1 star.In second i becomes 2 and stars are * X (2X2-1 =3) = 3 stars.




# star pattern 2:

for i in range(1):
     for j in range(4):
          print("*"*j)


# star pattern 3:
for i in range(1,k+1): # There  will be n lines for 1,n+1.
  
  
  print("*"*i,end="")# This is the program to print stars

  print("")







# star pattern 4:

g = int(input("Enter the number for loops:"))

for i in range(1,g+1): # It will print stars g times from 1 to g.
    if(i==1 or i==g):# If i is 1 as in start or g as in end ,
        print("*"*g,end="")# then print g stars
        # It will print g stars in first and last line because in first line i is 1 and in last line i is g. 

    else: # but if i is not 1 or g then,
        print("*" ,end="")# print 1 star 
        print(" "* (g-2),end="")# then leave g-2 spaces
        print("*" ,end="")# then print another star
    print("")#After that print a new line and repeat the above steps g-2 times.







# Multiplication table in reverse order:

n = int(input("enter a number:"))

for i in range(1,11):
    print(f"{n} X {11-i} = {n*(11-i)}") # In first line n is 4 and i is 1 .In next line n remains  4 which is constant and i increases to 2.It continues like this till i reaches 10.



