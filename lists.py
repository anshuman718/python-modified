mylist = ["bat" , "owl", "eagle","vulture" , "Lion" ]
#This is a type of list
yourlist = ["Dark forest" , "Night" ]
#this is the second list

mylist.insert(2,"vampire")
#This command inserts or adds an extra item which is not in the list at a specific place in between which is at position 2 in this case.
mylist.append("Dracula")
#This command also adds an extra item in the last of the list .Append means at the end.

mylist.extend(yourlist)

#This command is used to combine two lists

mylist.remove("eagle")
#This command removes a certain item from the list 

mylist.pop(4)

#This command also removes a certain item with the help of its location



print(mylist)

# Unlike strings ,lists are mutable.It is container to store a set of values.

list4 = ["harry","henry","Voldemort" ]

print(list4[0:2])

l1 = [4 ,6,66,843,5]

l1.sort()
print(l1)# The sort method of list arranges it in ascending

l1.reverse()

print(l1)# It will arrange it in descending order.

l1.insert(3,33333) # Insert 33333 in the list such that its index is 3 .
print(l1)

a = l1.pop(2)
# It will remove the item from position 2 in the list and returns the item which is removed.
print(a)

# Note: We can run a python file by typing its name in the terminal .We don't need to type the full name.We can write the first letters and press tab key it will auto complete the name.