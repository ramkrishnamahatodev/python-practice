# ! Parameters and arguments

# Parameters are the names in the definition. Arguments are the values you pass in.

def greet(name, greeting="Hello"):     # greeting has a default
    return f"{greeting}, {name}"

print(greet("Ram"))                        # Hello, Ram
print(greet("Ram", "Hi"))                  # positional
print(greet(greeting="Hey", name="Ram"))   # keyword

# ! return vs print

# print shows a value. return hands it back so you can use it. Without return, a function gives None.

score = 10

def change():
    score = 50      # a new local variable
    return score

print(change())     # 50
print(score)        # 10

# calculate_total(price, quantity=1) returns price × quantity.
# get_grade(mark) returns "A" for 80 or more, "B" for 60 or more, "C" for 40 or more, otherwise "F".
# get_stats(numbers) returns the lowest, highest and average, or None for an empty list.

def calculate_total(price,quantity=1):
    return price*quantity

print(calculate_total(500,5))

def get_grade(mark):
    if mark>=80:
        return "A"
    elif mark >=60:
        return "B"
    elif mark >=40:
        return "C"
    else:
        return "F"
    
print(get_grade(19))

def get_stats(numbers):
    if not numbers:
        return None
    else :
        return min(numbers),max(numbers),sum(numbers)/len(numbers)
    
print(get_stats([1,5,2,100,10,500]))