from pathlib import Path
with open(Path(__file__).with_name("password generator.py")) as file: # open the file and read it
    c=file.read()
    print(c)

if("secure" in c): # If the given word in the file then print the following:
    print("Yes!Secure is there")


print("End 1")
import random

def game():
    print("You are playing the game...")
    score = random.randint(1,100) # Import a random score between 1 and 24.
    # fetch the highscore.
    with open(Path(__file__).with_name("highscore.txt")) as k:
        highscore = k.read() # open and read the file 
        if(highscore!=""): # If file is not blank then convert the content or the highscore into integer.
            highscore= int(highscore)
        else: # but if this file is blank then take the highscore as 0.
            highscore = 0
    print("your score is .." ,score) # It will print the random score generated above.
    if(score>highscore or highscore==""): # If the score is greater than highscore then write this score in the highscore file as a string .
        w = open(Path(__file__).with_name("highscore.txt") , "w")
        w.write(str(score))
        w.close()
    else: # else write this in the file 
        w = open(Path(__file__).with_name("highscore.txt") , "w")
        w.write(str(f"The score is not greater than highscore."  ))
        w.close() # The file must contain a number as a score before we run a file or it should be empty .
    
        # write this highscore to the file.
    return score

game()


print("End 2")

def generateTable(s):
    table = ""
    for i in range(1,11): # It will print tables from 1 times to 10 times of the respective number.
        table +=f"{s} X {i} = {s*i}\n" # print s x i = the product.

    with open(f"tables/table_{s}","w") as f: # open the folder tables and write the table  generated using for loop in different files.The names of the files would be table_s where s is the number
        f.write(table) 
for i in range(5,9):


    generateTable(i) # Function call / generate the table from 5 to 8.


print("End 3 ")
    

word = "donkey"
with open(Path(__file__).with_name("donkey.txt"),"r") as s : # open the file and read it.
    contents = s.read()
contentNew = contents.replace(word, "'The animal'") # replace the word with the new word.
with open(Path(__file__).with_name("donkey.txt"),"w") as s:
    s.write(contentNew) # modify the file by writing the new word

print("End 4")

words = ["donkey","lion","tiger"]
with open(Path(__file__).with_name("donkey.txt"),"r") as s :
    contents = s.read()
for word in words:
  contents = contents.replace(word, "'The animal'" ) # Replace the words list with the new word and repeat this in a for loop .
with open(Path(__file__).with_name("donkey.txt"),"w") as s:
    s.write(contents) # Now open the file  and modify it by writing the new word.

print("End 5")

with open(Path(__file__).with_name("log.txt")) as q :
    content = q.read()
if("Python" in content):
    print("Yes! python is there in the file.") # open the  file and check if the word python is there in it.

print("End 6")

with open(Path(__file__).with_name("log.txt")) as q :
    lines = q.readlines()
lineno = 1
for line in lines:
    if("Python" in line):
      print("Yes! python is there in the file.Line no is:" ,lineno ) # The range is from 1 to the line in which python is there.
    lineno+=1 # It will run till the word is found and the lineno will be written.But why this is not working the code is not runnig it is not telling in which line the word is there.to fix this we can use the enumerate function in the for loop to get the line number of the word python in the file.it is as follows:

    for lineno, line in enumerate(lines, start=1):
        if("Python" in line):
            print("Yes! python is there in the file.Line no is:" ,lineno ) # The range is from 1 to the line in which python is there.
        # But we only want  to print the line number of the word python in the file and not all the lines so we can use break statement to break the loop when the word is found.
            break

print("End 7")

with open(Path(__file__).with_name("file2.py")) as n :
    content = n.read()

with open(Path(__file__).with_name("file2_copy.py"),"w") as j:
    j.write(content) # Make a new file and write the content of the previous file.

print("End 8")

with open(Path(__file__).with_name("file2.py")) as n :
    content1 = n.read()

with open(Path(__file__).with_name("file2_copy.py")) as n:
    content2 = n.read()

if(content1==content2):
    print("Yes these files are identical and same!") # check if two files are identical.

print("End 9")

with open(Path(__file__).with_name("file2_copy.py"),"w") as n:
    n.write("") # clear the file.

print("End 10")


with open(Path(__file__).with_name("practise set7.py")) as h :
    content = h.read() # open a file and read it
with open(Path(__file__).with_name("practise set 7.py"),"w") as h: # make a new file and write the content of the previous file.
    h.write(content)  # This is an indirect method to rename a file.

print("End 11")


# Txt files used in this : log,donkey,highscore and file2_copy.py