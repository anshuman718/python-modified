marks = {

    "harry": 100,
    "Voldemort": 45,
    "Oddysey": 65


}

print(marks.items()) # It will print all items in the dictionary.

print(marks.keys())# It will print all keys which are on the right hand side

print(marks.values())# It will print the value of all keys

marks.update({"harry" : 99})# It will update the existing key value pairs and can also add new key value pairs.
print(marks)

print(marks.get("harry")) # It will give the marks of harry ,prints none if the key is not present

print(marks["harry"])# It will return an error if key is not present.

print(marks.pop("Voldemort"))# It will remove the key

print(marks.popitem())# It will return the value which is removed from the dictionary and it removes the last inserted item.

print(marks) # It will print just harry because voldemort is removed by pop  and oddysey from popitem.
