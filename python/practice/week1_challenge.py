# ! The challenge (try it in 90 minutes): make one program with a menu that repeats until the user quits.

# 1. Temperature converter
# 2. Prime checker
# 3. Word counter
# 4. Quit
# Temperature: convert Celsius to Fahrenheit (c * 9 / 5 + 32) and back.
# Prime checker: say whether one number is prime. Reuse check_prime, but handle numbers below 2, because on its own it returns True for 0 and 1.
# Word counter: take a sentence, then show the total words and how often each appears.
# Use a function for each option and a while loop for the menu.
# For a wrong menu choice, print a message and show the menu again.
import math

def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a number")
            
def temperature_converter ():
    print("1) C to F")
    print("2) F to C")
    
    number=read_number("Please enter 1 or 2:")
    if number == 1:
        user_input=read_number("Please enter a number to convert temperature :")
        temperature =float(user_input)
        return (temperature * 9 / 5 + 32) 
    elif number == 2:
        user_input=read_number("Please enter a number to convert temperature :")
        temperature =float(user_input)
        return (temperature - 32) * 5 / 9
    else:
        print("Please choose 1 or 2")
        return temperature_converter()
    

def prime_check():
    number = read_number("Enter a number to check prime or not: ")
    if not number.is_integer():
        print("Please enter a whole number")
        return prime_check()
    user_input = int(number)
    if user_input<2:
        return False
    else:
        for number in range(2,math.isqrt(user_input)+1):
            if user_input % number == 0:
                return False
        return True
    

def word_count():
    user_input = input("Enter a sentence, then I show the total words and how often each appears :")
    list_of_word =user_input.lower().split()
    word_appears ={}
    for word in list_of_word:
        word_appears[word]=word_appears.get(word,0)+1
    return len(list_of_word),word_appears

while True:
    print("1. Temperature converter")
    print("2. Prime checker")
    print("3. Word counter")
    print("4. Quit")
    user_enter = input("select a option for the menu:")
    if user_enter == "1":
        print(temperature_converter())
    elif user_enter == "2" :
        print(prime_check())
    elif user_enter == "3":
        count,word_appears=word_count()
        print(count,word_appears)
    elif user_enter == "4":
        print("You quit the menu , come again. Have a good day!")
        break;
    else :
        print("you entered wrong option, select again")
        

