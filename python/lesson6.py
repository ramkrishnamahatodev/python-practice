import math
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
# multiply(*numbers) returns the product of all numbers (multiply(2, 3, 4) → 24).
# build_user(name, **extra) returns a dictionary containing the name and all the extra details.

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
    
result = get_stats([1,5,2,100,10,500])
if result:
    lowest , highest , average = result
    print(lowest,highest,average)
    

def multiply(*numbers):
    return math.prod(numbers)
print(multiply(2,3,4))

def build_user(name, **extra):
    user = {"name":name}
    user.update(extra)
    return user

print(build_user("Alice", age=30, city="New York"))



students = {"ram": 85, "asha": 45, "john": 72, "meena": 30}

def build_report(students):
    report = {}
    for name,mark in students.items():
        report[name]=get_grade(mark)
    return report

def count_grades(report):
    counts = {}
    for grade in report.values():
        counts[grade]=counts.get(grade,0)+1
    return counts

report = build_report(students)
print(report)
print(count_grades(report))