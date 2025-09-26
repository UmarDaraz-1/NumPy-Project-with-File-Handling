import random

def number_guessing_game():
    secret_number = random.randint(1, 100)
    attemts = 0

    print(" Welcome to the Number Guessing Game! ")
    print(" I am thinking of a number between 1 to 100 ")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print(" Invalid Input! Please enter a number.")
            continue
        
        attemts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print(f" Correct! The number was {secret_number}.")
            print(f"You guessed it in {attemts} attempts.")
            break

number_guessing_game()

