def greatest(a,b,k):
    
    if(a>b and a>k):
        return a
    elif(b>a and b>k):
        return b
    else:
        return k
a= 5
b = 943
k = 598437
print(greatest(a,b,k)) # Find the greatest number from a ,b and k





def temperature(fahrenheit):
    return 5*(fahrenheit-32)/9 # to convet into celsius use this formula.

fahrenheit = int(input("enter the temperature :")) 


print(temperature(fahrenheit))
print(f"{temperature(fahrenheit)} degree C") # print using f string
c = temperature(fahrenheit) 
print(f"{round(c,2)} degree C")# round off the digit of decimals




print("j")
print("k")
print("t",end="") # Don't print new line after t and o.
print("o",end="")




'''
sum(n)= 1+2......n
sum(4)=1+2+3+4
sum(n)=sum(n-1) + n
'''

def sum(n):
    if(n==1):
        return 1 # If n is 1 then sum of n is 1.
    return sum(n-1) + n #else statement if n is not 1
n = int(input("enter the number:"))

print(sum(n))




def pattern(t):
    if(t==0):
        return # If t is 0 then return nothing
        
    print("&" *t) # print & t times
    pattern(t-1) # then t-1 times

t = int(input("Enter the number :"))
pattern(t)



def convert(inch):
    return inch * 2.54
i = 12
print(f"The corresponding value of inch to cms is {convert(i)}")




def list(mylist,word):

    for item in mylist:
        mylist.remove(word)
        return mylist


mylist = ["Variable","car","Datatypes","Constant"]

print(list(mylist,"car")) # remove car and print the rest of items.



def list(mylist,word):
    n = []

    for item in mylist:
        if not(item ==word):
            n.append(item.strip(word)) # strip the word if word is present in item of list.
    return n

        


mylist = ["Variablear","ar","Datatypes","Constantar"] # Remove ar from list's items and print the rest.

print(list(mylist,"ar"))



def multiply(Number):
    for i in range(1,11): # print from 1 to 1o.
        print("N X i = " ,Number*i) # print number* 1,then number *2 and so on where 1 and 2 are i till 10.
        

multiply(8) # Function call