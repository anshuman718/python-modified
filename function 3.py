'''
factorial(1) =1

factorial(3)= 1 x 2 x 3 

factorial(5)=1 x 2 x 3 x 4 x 5 

factorial(n) n x n-1 .....3 x 2 x 1

factorial (a)=a*factorial(a-1)

'''


def factorial(n):
    if n==1 or n==0:
        return 1

    
    return n*factorial(n-1) 


n = int(input("Enter any number:"))
print("The factorial is :" , factorial(n))  


# Recursion is when a function calls itself to solve a problem by breaking it into smaller subproblems.