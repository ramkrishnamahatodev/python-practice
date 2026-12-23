# ! Chapter 2: Strings and indexing
# A string is an ordered sequence of characters, so each one has a position.

city = "delhi"
# d  e  l  h  i
# 0  1  2  3  4
#-5 -4 -3 -2 -1

print(city[0])     # d
print(city[-1])    # i

# Slicing takes a part: text[start:stop:step]. start is included and stop is not.

print(city[0:3])   # del
print(city[3:])    # hi
print(city[::-1])  # ihled (reversed)

full_name = "  ram krishna  "
clean_name = full_name.strip().title()   # "Ram Kumar"
name_parts = clean_name.split()          # ["Ram", "Kumar"]
new_city = city.replace("d", "D")        # "Delhi"

language = "python"
print(language[1])
print(language[-2])
print(language[0:2])
print(language[2:])

email = "  RAM@Gmail.com "
original_email=email.strip().lower() #ram@gmail.com
print(original_email)
user_name = original_email.split("@")[0]
print(user_name) 