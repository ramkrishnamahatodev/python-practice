# !Our chapters

# Variables and data types
# Strings and indexing
# Conditions and loops
# Lists and tuples
# Dictionaries and sets
# Functions
# Files and errors
# Classes and modules

# !Variables and data types
# In Python, a variable is a name that points to an object. Variables are created when you assign a value to them. Python is dynamically typed, which means you don't have to declare the type of a variable when you create it. The type is inferred from the value assigned.

a=[1,2]
# a=b   # same list, second name
b=a.copy()   #To get a separate list, use b = a.copy().
a.append(3)
print(a)
print(b)
print(a is b)

# Every object has a type: int (10), float (2.5), str ("Ram"), bool (True) or NoneType (None).Lists, dictionaries and sets are mutable (can be changed). Numbers, strings and tuples are immutable (cannot be changed).
x=5
y=x
y=y+1
print(x,y)


p = [10, 20]
q = p
r = p.copy()
q.append(30)
r.append(40)
print(p, q, r)

name = "ram"
name.upper()         # makes "RAM", then discards it
print(name)          # ram

name = name.upper()  # point name to the new string
print(name)          # RAM

city="delhi"
big =city.upper()
print(city, big)

nums=[3,2,1]
result = nums.sort()
print(nums, result)