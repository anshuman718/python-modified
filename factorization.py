import sympy as sp # Imports the module as sp
def factorize_expression(expr): # We have made a function with the name of factorize_expression


  x = sp.symbols('x') 
  y = sp.symbols('y') # we have defined two variables x and y
  try:
    expression= sp.simplify(expr) # It will simplify the expression given.
    factored_expr = sp.factor(expr) # It will further factorize the expression.
    return factored_expr 
  except Exception as e:# If there is any error in the expression it will return the error message as a string.
    return str(e)# The str function is used to convert the error message into a string format so that it can be returned by the function.


expression = [
  'x**2 +2*x + 1',
  'x**2 - 4 ',
  'x**2 +4*x+4',
  'x*y+x+y+1',
  'x+6454+y*3/x*y+64',
  'x**2 +2*x*y+y**2'
]

for expr in expression:
  factored_expr = factorize_expression(expr) # We are calling the function for each expression in the list and storing the factored expression in the variable factored_expr.
  print(f'Expression: {expr}') # print the expression first then the factored expression.
  print(f'Factored Expression : {factored_expr}') 
  print('----') # After that print this as a closure.



a = "owl" 
while not a .isprintable(): # If a is not printable then print a.upper otherwise print a .
 print(a.upper())

else:

  print(a)

bomb = ["Bang","BOOM","pow"]

print(6*bomb)
print(5*bomb) # When we multiply a list with an integer it will repeat the list that many times. So 6*bomb will repeat the list bomb 6 times and 5*bomb will repeat the list bomb 5 times.
print(6*bomb)
print(5*bomb)

import platform # This is used to import the platform module which provides a way to access the underlying platform’s identifying data, such as the operating system, version, and architecture. It allows us to get information about the system on which the code is running.

q = platform.system()
print(q)

r = dir(platform) # It will print all the function and variable names of any module. This is known as the dir command
print(r)

import pyautogui # This is used to import the pyautogui module which provides functions for controlling the mouse and keyboard, as well as other GUI automation tasks. It allows us to automate interactions with the graphical user interface of the operating system.
t = dir(pyautogui) # It will print all the function and variable names of the pyautogui module. This is known as the dir command.
print(t)
