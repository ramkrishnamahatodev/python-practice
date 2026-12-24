import math
import random
# ! 1. FizzBuzz: for numbers 1 to 30, print "Fizz" for multiples of 3, "Buzz" for multiples of 5 and "FizzBuzz" for both.
# ! 2. Prime finder: print all primes up to a number you enter.
# ! 3. Guessing game: guess a secret number, with a count of attempts.

for number in range(1,31):
    if number % 15 == 0 :
        print("FizzBuzz",number)
    elif number % 3 == 0 :
        print("Fizz",number)
    elif number % 5 == 0 :
        print("Buzz",number)
    else :
        print(number)

entered_number = int(input("Enter a number you want to check primes number upto that number : "))
prime_numbers = []
def check_prime(number):
    for check in range(2,math.isqrt(number)+1):
        if number % check == 0:
            return  False
    return True 
    
if entered_number<2 :
    print("You Entered a number which is Less then 2")
else:
    for check_number in range(2,entered_number+1):
        if check_prime(check_number):
            prime_numbers.append(check_number)
    print(prime_numbers)


secret_number = random.randint(1,100)
user_can_try_attempts = 5

def guess_the_number(number) :
    print("You have remaining guess is : ",number)
    
    user_entered = int(input("guess the number : "))
    if secret_number == user_entered :
        print("Yaa! You successfully guess the number you are a true winner!",secret_number )
        return True
    elif user_entered>secret_number:
        print("Number is High")
        return False
    else:
        print("Number is Low")
        return False
        
    
print("Lets play guess the number game ")
for remaining in range(user_can_try_attempts,0,-1):
    guess_or_not = guess_the_number(remaining)
    if guess_or_not:
        break
else:
    print("Game over! The number was", secret_number)
