i = 5
while(i<9):
    print(i)
    i+=1

    # it will print i till it is smaller than 9.

    '''output:
   5
   6
   7
   8
   '''



l = [1,3,"henry",False,"George"]


i = 0
while(i<len(l)):
    print(l[i])
    i+=1
 # It will print items of the list i times till i is smaller than length of the list which 5 ,currently i is 0 and total items in list is 5.It will print first item and become 1 from 0 ,then it will print second item and become 2 from 0.This will continue till it becomes equal to 5 .

fruits = ["apple","grapes","watermelon","guava","pumpkin"]
for c in fruits:
    if c=="watermelon":
        break
    print(c)

    # It will print fruits name till it reaches grapes .The program will stop just as it reaches grapes.We can also use continue to skip the item and continue with next.