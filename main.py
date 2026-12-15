# Number Guessing Game
import random

secret = random.randint(1, 100)
attempts = 0
guess = 0
print("Welcome to the Number Guessing Game!")

while guess != secret:
    guess = int(input("Your  guess:"))
    attempts += 1

    if guess < secret:
       print("Too Low")
    elif guess> secret:
        print("Too high")
    else:
        print(f"Correct! You got it in {attempts} attempts.") 





   

