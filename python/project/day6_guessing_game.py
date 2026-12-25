import random
# ! Number Guessing Game v2 (about 3 hours). Save it as python/day6_guessing_game.py.

# Requirements

# Let the player choose a difficulty:
# Level	Range	Attempts
# Easy	1-50	8
# Medium	1-100	7
# Hard	1-500	9
# Say "too high" or "too low" after each guess.
# Reject text, decimals and out-of-range numbers without using up an attempt.
# Show the secret number if the player loses.
# Ask "Play again? (y/n)".
# Keep a best score (fewest attempts) for each level while the program runs.

# Plan your functions

# python
# def choose_level():       # returns the level name
# def read_guess(limit):    # returns a whole number from 1 to limit
# def play_round(level):    # returns attempts used, or None if lost
# def main():               # play-again loop and best scores

# Store the settings in a dictionary:

# python
# LEVELS = {"easy": (50, 8), "medium": (100, 7), "hard": (500, 9)}
# limit, attempts = LEVELS["easy"]

# Build it in this order, running after each step: read_guess, then play_round, then choose_level, and finally main with best scores.

LEVELS = {"easy": (50, 8), "medium": (100, 7), "hard": (500, 9)}


print("Welcome to the Number Guessing Game!")

def choose_level():
    print(LEVELS)
    level = input("Write easy or medium or hard to choose level").strip().lower()
    if level in LEVELS:
        return level
    else:
        print("You write wrong level, please write easy or medium or hard .")
        return choose_level()

def read_guess(limit):
    while True:
        text = input(f"Guess a number from 1 to {limit}: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number")
            continue
        if value<1 or value>limit:
            print(f"Out of range, use 1 to {limit}")
            continue
        return value

def play_round(level):
    limit, attempts = LEVELS[level]
    secret_number =random.randint(1,limit)
    for attempt in range(1,attempts+1):
        guess_number =read_guess(limit)
        
        if guess_number == secret_number :
            return attempt
        elif guess_number> secret_number:
            print("too high")
        else:
            print("too low")
    print("the secret number was" ,secret_number)
    return None

def main():
    best_scores = {}                  
    while True:
        level = choose_level()
        result = play_round(level)

        if result is not None:
            print(f"You won in {result} attempts.")
            best_scores[level] = min(result, best_scores.get(level, result))
        print("Best scores:", best_scores)

        if input("Play again? (y/n): ").strip().lower() != "y":
            break
main()