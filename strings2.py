#Topic - Skipping in strings and methods of strings

a = "012345678"

print(a[0:8:2])#It will print from 0 to 7 (8 is not included) skipping 2 numbers in between them.

f = "abcdefghijklmnopqrstuvwxyz"

print(f[10:20:8])# It will print from k to s (positon 10 to 19) by skipping 8 numbers in between.


print(len(f))# It prints the length of the string.

print(f.endswith("ks"))#If the letter or string ends with ks then result will be true else it will be false.

print(f.startswith("ABC"))# The string starts with abc not ABC.so the output is false.

print(f.capitalize())# It only captalize the starting letter of the string.

index = f.find("k")# It prints the position of k in the string.
print(index)

print(f.replace("v","k"))# It will replace v with k in the string.


# We can use various methods of strings to change something


# Topic - Escape sequence in strings:

'''a = "The name of Batman in real life is Bruce Wayne

The actors names are Christian bale,Robert pattinson,Ben affleck"

print(a)'''

# The output will show unterminated string literal because we can't use this method to print new line in a string.

a = "The name of Batman in real life is Bruce Wayne \nThe actors names are Christian bale,Robert pattinson,Ben affleck"
# Backslash and n are the special characters used for new line.They are known as escape sequence characters.

print(a)


m = "The name of Batman in real life is Bruce Wayne \nThe actors names are\" Christian bale\",\"Robert pattinson\",\"Ben affleck\""
print(m)

# we can't normally print double quotes in a string because it will confuse the computer where the string is ending.Rather we can use \"\".

# We can make a string with single quotes also .In that case we can use \'\' to print single quote.

# we can use\\ to print a backslash in a string.