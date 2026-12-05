#TOPIC : DATA TYPES AND CHANGING DATA TYPES



a = 45 

v = 4.47

f = "455"

print(type(a))
print(type(v))
print(type(f))
# In the above command python will tell us the data type of the respective variables.
c = int(f)
d = str(v )

k = float(a)

print(c,d,k)

print(type(c))

print(type(d))

print(type(k))
#There are different types of data in python like there are different types of numbers .For example,integer ;float;string etc.
# We can also change the data type of a given variable as shown above.

v = 5>6
print(v)

# The example just above with variable v is of a boolean data type .The answer is either True or False.It will be true if five is greater than six or it will be false if five is not greater than six.


h = None 
#This is a non data type.It indicates that  the variable contains nothing.

batman = 6.4


height = (type(batman))# This tells us the type of the variable a .

print(height)

weight = int(batman) # Type of batman changes from float to integer

print(weight)

print(type(weight))#The type of weight changes from float to int because we have changed type of batman.