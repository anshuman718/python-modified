# Set intersection and union:

f = {38,48,394,939}
f2 = {79,38}

print(f.union(f2)) # It will add two sets with no value repeated

print(f.intersection(f2)) # It will print the item which is in both sets.

print(f-f2) # It will print the values which are not in both sets.

print(f.issubset(f2))# It will tell us whether a subset is present or not. Output will be false because f2 is not subset of f.

# Sets are unodered.