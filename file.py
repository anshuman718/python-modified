'''
The random-access memory is volatile, and all its contents are lost once a program 
terminates. In order to persist the data forever, we use files.

'''

t = open("snake water gun.py")
data = t.read()
print(data)
t.close() # It closes the opened file.
# The same can be done with the with statement.
with open("factorization.py") as y:
    print(y.read()) # We don't need to write close.





string = """'''annotated-types              0.7.0
anyio                        4.10.0
cachetools                   5.5.2
certifi                      2025.8.3
charset-normalizer           3.4.3
colorama                     0.4.6
comtypes                     1.4.11
google-ai-generativelanguage 0.6.15'''"""

r = open("file2.py","w") # creates a new file and writes the contents of the string in the file. The file gets modifies everytime we run the program.If we use a instead of w it will append the file.Append means to add something in the end.
r.write(string)
r.close()



i = open("if,else,elif.py")
lines = i.readlines() # This makes a list with all lines from the file.
print(lines,type(lines)) # It prints the list
i.close # close the file


i = open("if,else,elif.py")
line=i.readline() # This will read the first line in the file and store it in the variable line. The readline() function reads a single line from the file and returns it as a string. Each time we call readline() it will read the next line in the file until it reaches the end of the file where it will return an empty string.
while(line!=""): # till the line is not equal to a blank line print the lines.
    print(line)
    line=i.readline() 
    
i.close()


i = open("if,else,elif.py") # open the file
lines=i.readlines() # read all  the lines
for index in range(1,len(lines)): # the range is from 1 to length of the file or total lines in the file
    
    print(index)
i.close() # close the file




# extra file used: file2.py



i = open("if,else,elif.py") 
line=i.readlines()# This makes a list with all lines from the file.
while(line!=""): # till the line is not equal to a blank line print the lines.
    print(line)# It will print the list of lines in the file.
    line=i.readline()  # This will read the next line in the file and update the line variable with that line. So in the next iteration of the while loop it will check if the line is not equal to a blank line and if it is not then it will print that line and then read the next line and so on until it reaches the end of the file where it will read a blank line and then it will exit the while loop.
    
i.close()
