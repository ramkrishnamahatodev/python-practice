# ! Chapter 4: Lists and tuples

# A list can be changed. A tuple cannot, so use it for values that belong together and shouldn't change.

scores = [45, 80, 62]
scores.append(91)          # add at the end
scores.insert(0, 10)       # add at position 0
scores.remove(45)          # remove by value
last_score = scores.pop()  # remove and return the last item
# print(sorted(scores))      # new sorted list, original unchanged

position = (100, 250)      # tuple
pos_x, pos_y = position    # unpacking


# A list comprehension builds a list in one line:

passed = [score for score in scores if score >= 50]

# print(passed)

# It means: take each score, keep it if it's 50 or above.


# players = [("ram", 80), ("asha", 45), ("john", 92), ("meena", 30)]
# Print each player's name and score using unpacking.
# Use a list comprehension to get the names with 50 or more.
# Print the name of the top scorer.

# top_scorer = -1
# top_player_name =""
# for player in players:
#     name, score = player
#     print("Player name : ",name)
#     print("Player score : ",score)
#     player_list = [marks[0] for marks in players if marks[1]>=50]
#     top_scorer = max(score, top_scorer)
#     if top_scorer ==score:
#         top_player_name = name

# print("---------------------------")
# print("Top player : ",top_player_name)
# print("Top scorer : ",top_scorer)
# print("Player list : ",player_list)


# top_player_name =""
# high_score =-1
# for player,score in players:
#     print("Player : ",player ,"\n" "Score : ",score)
#     high_score = max(high_score,score)
#     if high_score==score:
#         top_player_name=player
    
# player_list = [marks[0] for marks in players if marks[1]>=50]

# print("Top player : ",top_player_name)
# print("Player list : ",player_list)

# passed_players = [name for name, score in players if score >= 50]
# top_name, top_score = max(players, key=lambda player: player[1])
# print(top_name)
# print(passed_players)


# Find the lowest scorer using min.
# Make a list of only the scores: [80, 45, 92, 30].
# Find the average score.
# Get the names of players who scored below 50.
# Sort the players from highest to lowest score. Hint: sorted(..., key=..., reverse=True)
# Print the top 2 players using slicing.
# Make a list like [("ram", "pass"), ("asha", "fail"), ...], where 50 or more is a pass.
# Challenge: find the player with the longest name.

# players = [("ram", 80), ("asha", 45), ("john", 92), ("meena", 30)]

# bottom_name,bottom_score = min(players ,key = lambda player: player[1])
# print(bottom_name)

# only_score = [score for name,score in players ]
# print(only_score)

# # total =0
# # for score in only_score:
# #     total += score
# # print(total/(len(only_score)))

# total = sum(only_score) / len(only_score)
# print(total)

# below_fifty = [name for name,score in players if score<50]
# print(below_fifty)



# highest_to_lowest = sorted(players,key=lambda player:player[1],reverse = True)
# print(highest_to_lowest)

# print(highest_to_lowest[0:2])

# # longest_name , score= max(players,key=lambda player:len(player[0])) 
# longest_name = max(players, key=lambda player: len(player[0]))[0]
# print(longest_name)


# pass_or_fail = []
# for name,marks in players:
#     status = "pass" if marks >= 50 else "fail"
#     pass_or_fail.append((name, status))


# print(pass_or_fail)


players = [("ram", 80), ("asha", 45), ("john", 92), ("meena", 30)]

# Add ("kiran", 67), then remove meena.
# Count how many players passed.
# Find the second highest scorer.
# Make a new list where everyone gets 5 bonus marks.
# Challenge: find the highest score using a loop, without max, min or sorted.

players.append(("kiran",67))
players = [player for player in players if player[0]!="meena"]
print(players)

second_highest = sorted(players,key= lambda player:player[1])[-2]
print(second_highest)

bonus_list = []
highest_score = -1
for name,marks in players:
    bonus_list.append((name,marks+5))
    if highest_score<marks:
        highest_score=marks
        
print(bonus_list)
print(highest_score)

# status =0
# for name,marks in players:
#       if marks >= 50 :
#           status +=1
# print(status)

passed_count = sum(1 for name, score in players if score >= 50)
print(passed_count)




