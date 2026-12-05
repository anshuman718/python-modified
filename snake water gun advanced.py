'''
1 for snake
-1 for water 
0 for gun

'''
def game():

 import time

 computer = int(time.time()%3) -1  # This will allow the computer to take random choices.


 youstr = input("Enter your choice:") # Enter the choice in letters


 youDict = { 's': 1 ,'w' : -1 ,'g' : 0 }# convert the choice in numbers


 you = youDict[youstr]# Take the number of user

 if((computer-you) ==-1 or (computer-you)==2): # The difference between computers  and user's is -1 or 2 if the user is losing game.
    print("You lose!")

 else:
    print("You won!")
game()
game()
game()
game()
game()
game()