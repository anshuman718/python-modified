# Case 1:

a = (input("enter your name:"))

b = "Good afternoon"

print(b,a)

print(f"Good afternoon {a}") # This will mark the string as f and string will be written first followed by name.


print("Good afternoon " + a+ "")# We have added two strings here 
 # Case 2:

letter = '''Dear <|Name|>,
     
     you are selected.
     
     <|Date|>'''

a = (input("Enter your name:"))
b = (input("Enter the date:"))

print(letter.replace("<|Name|>",a ).replace("<|Date|>",b))# Here we have first said to replace name with a and it will give a new string then we have again repalced date with b.In this way we can form a chain.

# Case3:

j = "Henry is an american cartoon show which shows the story of a boy named  Henry."

print(j.find("  ")) # If the output is -1 it means that this doesn't contain double space.If any other number comes it means it contains.

print(len(j))

# Case 4:
g = "Henry  is  an american cartoon  show which shows the story of a boy named  Henry"

print(g.replace("  "," "))# It will replace double space with single space in the string.

# These methods of strings print a new string but the original string remains the same.This is known as immutability of strings.Strings are immutable.

# Case5:

letter = "Dear Harry,\n\tThis python course is very nice .\nThanks!"
# Here we have formatted the letter by using escape sequence characters. We can use \n to  print a new line and \t to print a tab's space.
print(letter)