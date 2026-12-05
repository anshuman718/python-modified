for i in range(1,400):

    for j in range(4):
        for f in range(9):

         print(f,end="  ")

    print()

# It will first execute f and print from 0 to 8 and increament by 1 then it will execute f and print this 0-8 4 times and then it will execute j and print 0-8(4times) 400 times. new line will be printed in f because we have given end 


for b in range(1,100,1):
   print(b)

   # It will print b starting from 1 till 99 and will do increament by 1.


for i in range(1,3):
   for j in range(2):
      for h in range(1,5):
         print(h)
else:
   print("Done")# print in the end when the condition becomes false.
         # It will print [{(h:1-4)j:2 times}i: 2 times].In total it will print 1 to 4 (j*i) or (2*2)  which is 4 times. 


for i in range(1,3):# Print 2 times 
   for t in range(1,3):# print 2 times
      for h in range(1,3):# print 2 times
         for r in range(1):# print 0 

            print(r)# In total print 0 {2*2*2} or 8 times.

# Infinite loop:
u = 0
while True:
      
   print(u)
   u+=1