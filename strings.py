


# We can't change an existing string

character = "JamesBond" # The position of each letter is in the form of numbers.It starts from 0 .For example the position of J is 0 ,of a is 1. 

charactershort = character[5:9] # when we write 0:c it means that the computer will print from 0 to b and c is not included ,similarly when we write 5:9 computer prints from 5 to 8 and 9 is not included.

print(charactershort)

characterfirstletter = character[0]# It will print the letter at position zero.

print(characterfirstletter)


villian = "Jacquelinedephonix "

villian_last_name = villian[-7:-1] # The position is also in negetive if we count from left hand side .The position of x is -2 and the position of space is -1 ,that of p is -7 ,and of J is -19.


villian_last_name1= villian[12:19]# we can convert the negative positions into corresponding positive integers.


print(villian_last_name)# it will print the letters from position of -7 to -2 excluding -1.


print(villian_last_name1)# Its output will also be the same we have just converted it into positive integers.


print("first letter of name of villian:", villian[-19])# The position of J is -19 .so the output is J.

print(len(villian))# prints the length of full name which is 19


print(len(villian_last_name))# prints the length of last name which is six

print(villian[:9])# If nothing is written where to start from then it is by default zero.

print(villian[0:])# If nothing is written in the end it means -1 is there by default .It is same as [0:-1]

