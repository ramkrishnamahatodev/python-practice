# !Chapter 5: Dictionaries and sets

# Dictionary: find a value by its key

# In a list you look things up by position. In a dictionary you use a name (key). Python turns the key into a number called a hash to jump almost straight to the value, so it doesn't need to check items one by one. That's why keys must be unchangeable types, such as strings, numbers or simple tuples.

# player_scores = {"ram": 80, "asha": 45}

# print(player_scores["ram"])             # 80
# player_scores["john"] = 92              # add
# player_scores["asha"] = 55              # update
# del player_scores["ram"]                # delete

# print(player_scores.get("meena"))       # None, no error
# print(player_scores.get("meena", 0))    # 0, your default
# print("john" in player_scores)          # True, checks keys

# for name, score in player_scores.items():
#     print(name, score)
    
# # !Set: unique items only

# python_students = {"ram", "asha", "john"}
# git_students = {"john", "meena"}

# print(python_students & git_students)   # in both
# print(python_students | git_students)   # in either
# print(python_students - git_students)   # only in the first


words = ["python", "api", "git", "python", "sql", "api", "python"]
# # Print the unique words.
# # Count each word using a dictionary. Hint: .get(word, 0) + 1
# # Print only the words that appear more than once.

# unique_words =set(words)
word_count_dictionary ={}
for word in words:
    word_count_dictionary[word]= word_count_dictionary.get(word,0)+1
    
# print(unique_words)
# print(word_count_dictionary)

# for word ,count in word_count_dictionary.items():
#     if count>1:
#         print(word)


marks = {"ram": 80, "asha": 45, "john": 92, "meena": 30}
python_students = ["ram", "asha", "john", "ram"]
git_students = ["john", "meena", "asha"]
# Print the name with the highest marks. Hint: max(marks, key=...)
# Make a dictionary of only those who scored 50 or more.
# Print the students who are in both courses.
# Print the students who are in Python but not Git.
# Find the most frequent word in your word_count_dictionary.
# Challenge: group these words by first letter:

highest_mark = max(marks, key=lambda name:marks[name])
print(highest_mark, marks[highest_mark]) 
score_above_fifty = {}
for name,score in marks.items():
    if score>=50:
        score_above_fifty[name]=score
print(score_above_fifty)
who_are_in_both_course = set(python_students) & set(git_students)
print(who_are_in_both_course)

ony_in_python =set(python_students)-set(git_students)
print(ony_in_python)

most_frequent_word = max(word_count_dictionary,key=lambda name :word_count_dictionary[name])
print(most_frequent_word,word_count_dictionary[most_frequent_word])

topics = ["api", "git", "agent", "sql", "set"]
grouped = {}
for topic in topics:
    first_letter = topic[0]
    if first_letter not in grouped:
        grouped[first_letter] = []
    grouped[first_letter].append(topic)
    
print(grouped)

players = ["ram", "asha", "john", "meena", "kiran","asish"]
player_groups ={}

for player in players:
    name_length = len(player)
    if name_length not in player_groups:
        player_groups[name_length]=[]
    player_groups[name_length].append(player)
    
print(player_groups)