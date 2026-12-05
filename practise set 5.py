words = {

"Batman": "Bruce wayne",
"Lex luthor":"General",
"Captain America": " Steve rogers"

}

word = (input("Enter the characters name to get his real name:"))

print(words[word])

# This program tells us the value of the corresponding key which we will enter.

s = set() 


N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))
N = int(input("Enter the number:"))
s.add(int(N))

# shortcut to paste is alt shift and down arrow key to paste downwards.

print(s)


j = { 15,"15"}

print(j)


h = set()


h.add(5)

h.add(5.0)

h.add("5")

print(h)

print(len(h))# Value of 5 and 5.0 are same .Python only looks at value not a data type during comparison .

g = {




}

print(type(g))


name =(input("Enter the name:"))
language = (input("Enter the language:"))

g.update({name:language})


name =(input("Enter the name:"))
language = (input("Enter the language:"))

g.update({name:language})


name =(input("Enter the name:"))
language = (input("Enter the language:"))

g.update({name:language})


name =(input("Enter the name:"))
language = (input("Enter the language:"))

g.update({name:language})

print(g)# If the name of the same person is given twice then the key pair in dictionary will be the most recent one.If languages of 2 person are same then both will be printed .Values can be same.


t = {4,6,3,"Henry" ,[4,6,7]}

t[5][0] = 5

print(t) # We can't include list in set because  lists are not hashable and set items are hashable. 



# Immutable and hashable table:

'''Type  	Mutable?	Hashable?
   list	    ✅ Yes	   ❌ No
   dict	    ✅ Yes	   ❌ No
   set	    ✅ Yes	   ❌ No
   tuple	❌ No	   ✅ Yes (if elements are hashable)
   str	    ❌ No	   ✅  Yes  '''


# Mutable means it can be changed and hashable means having fixed identity .If an object is mutable it can't be hashable.
# sets itself is not hashable but the items it contains are hashable .Therefore, lists can't be included in sets as lists are not hashable and set items are hashable.