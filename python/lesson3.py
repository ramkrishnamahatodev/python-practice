# ! Chapter 3: Conditions and loops

# Python checks conditions from top to bottom and runs only the first true block. A for loop takes one item at a time, while a while loop repeats as long as its condition is true.

for number in range(1,6):  # 1 to 5, 6 is not included
    if number % 2 == 0:    # % gives the remainder
        print(number, "even number")
    else:
        print(number, "odd number")

attempts = 0
while attempts <3:
    attempts +=1                # without this, it never stops
    print("Attempt",attempts)
    
# break leaves a loop, and continue skips to the next round.


emails = ["RAM@Gmail.com ", "asha@yahoo.com", "wrong-email", " John@GMAIL.com"]
# Loop through the list. Clean each email, print invalid if it has no @, otherwise print the username. At the end, print how many Gmail addresses there are.

gmail_users = []

for email in emails:
    clean_email = email.strip().lower()

    if "@" not in clean_email:
        print("invalid email:", clean_email)
        continue                      # skip to the next email

    username = clean_email.split("@")[0]
    print(username)

    if clean_email.endswith("@gmail.com"):
        gmail_users.append(username)

print("Gmail addresses:", gmail_users)
print("Gmail count:", len(gmail_users))
