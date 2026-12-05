a = (2,4,4,56,3)

print(type(a))

#List is mutable but tuple is immutable.

#We can make an empty tuple like this:

b = ()
print(type(b))

#We can make a tuple with only one element by inserting comma after the element:

v = (5,)
print(type(b))

#a[0] = 444  We can't change  a tuple.

print(a)

print(a.count(45))

# This method returns number of occurrences of value.

print(a.index(56)) #Return first index of value.

#Raises ValueError if the value is not present.

#These methods don't change the original tuple ,they create a new tuple.

repeated = a*3

print(repeated)# This is used to repeat items in a tuple.

print(4 in a) #This method is used to check if a certain item is in a tuple or not.

print(len(a))


