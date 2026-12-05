'''
1 for snake
-1 for water 
0 for gun

'''
import time

computer = int(time.time()%3) -1  # This will allow the computer to take random choices.


youstr = input("Enter your choice:") # Enter the choice in letters


youDict = { 's': 1 ,'w' : -1 ,'g' : 0 }# convert the choice in numbers


you = youDict[youstr]# Take the number of user

if(computer== -1 and you == 1 ) :
    print("you won!,snake drank the water")

elif (computer==-1 and you==0):
      print("you lose,water will break the gun")

elif(computer==1 and you ==-1):
           
           print("you lose,snake will drink the water")

elif(computer==0 and you ==-1):
     
     print("you won!,water broke the gun")


elif(computer==0 and you ==1):
     print("you lose")

elif(computer==1 and you==0):
      print("You won! ,snake is killed")


else:
     print("something went wrong") # We have given certain conditions to tell the computer who will win in which case computer or player.
