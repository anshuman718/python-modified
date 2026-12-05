for i in range(5,500,5):
    print(i)

# for loop with lists
l = [3,5,2,6,3,64]
for i  in l:
    print(i)

# for loop with tuple
g = (4,6,3,6,34,6,4)

for i in g:
    print(i)

else:
    print("done") # when there will be none value left to print it will print the else statement.



for i in range(50):
    if(i==8):
        break # exit the loop right now

    print(i)



for y in range(555):
    if(y==345):
        continue # skip this iteration \skip 345 and continue the remaining loop
    print(y)



for q in range(45):
    pass # it instructs to do nothing 


i = 0
while(i<23):
    print(i)
    i+=1